# Sonoplastia sincronizada com animação

## Preparação

Use a versão final aprovada. Anote os tempos reais (não apenas o roteiro estimado). Para inspeção, extraia quadros com FFmpeg; exemplo, duas imagens por segundo:

```bash
mkdir -p review_frames
ffmpeg -i input.mp4 -vf 'fps=2,scale=240:-2' review_frames/frame_%04d.jpg
```

Marque os momentos em que o componente começa a surgir e se encaixa. Se o vídeo está em 30 fps, frame N na sequência indexada a partir de zero ocorre em N/30 segundos. Para sincronizar cliques curtos, use esse índice ou inspecione quadros vizinhos.

## Folha de eventos

Cada cue tem tempo em segundos, tipo, duração, nível de pico em dBFS, panorama (-1 esquerda, +1 direita), e descrição opcional. O JSON deve corresponder ao vídeo real; não reutilize tempos de outro vídeo.

```json
{
  "duration": 6,
  "seed": 7,
  "cues": [
    {"time": 0.25, "type": "draw", "duration": 0.45, "level_db": -18, "pan": 0, "detail": "contorno"},
    {"time": 1.10, "type": "brickrise", "duration": 0.6, "level_db": -16, "pan": -0.3, "detail": "parede sobe"},
    {"time": 1.70, "type": "concrete", "duration": 0.25, "level_db": -13, "pan": -0.3, "detail": "parede encaixa"},
    {"time": 2.35, "type": "wood", "duration": 0.18, "level_db": -15, "pan": 0.25, "detail": "degrau"},
    {"time": 3.10, "type": "glass", "duration": 0.24, "level_db": -17, "pan": 0.2, "detail": "vidro encaixa"},
    {"time": 4.00, "type": "water", "duration": 1.70, "level_db": -16, "pan": 0.15, "detail": "água"}
  ]
}
```

Tipos disponíveis: wood, concrete, brickrise, metal, glass, soft, switch, draw, swish, wheel, water, leaf. Produção local de sons estilizados por ruído filtrado, transientes e ressonâncias; nenhum sample externo ou música. A duração aceita é até 360s; para vídeo longo, gere seções com continuidade e una-as. O nível é pico aproximado individual, não loudness final. Ajuste ouvindo.

## Render e mix

Requisitos: Python 3, NumPy, SciPy e FFmpeg (para leitura da voz e mux final). Não instale dependências desconhecidas ou pagas sem autorização.

```bash
python3 scripts/render_foley.py cues.json fx.wav --voice narracao.mp3 --gain-db 2
```

Sem voz, omita `--voice`. Com voz, o FX recebe redução suave nos picos das sílabas. Use sons somente em ações que fazem sentido, não por obrigação de preencher o silêncio. Ajuste a relação entre voz e efeitos pela audição, controle de pico e inteligibilidade.

Para vídeo já narrado (preserva a imagem byte a byte):

```bash
ffmpeg -i video_narrado.mp4 -i fx.wav \
  -filter_complex "[0:a]aresample=48000,aformat=channel_layouts=stereo[v];[1:a]volume=1.0[fx];[v][fx]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.94:level=false:latency=true[a]" \
  -map 0:v:0 -map "[a]" -c:v copy -c:a aac -b:a 192k -movflags +faststart final.mp4
```

Para vídeo sem voz que deve receber apenas FX:

```bash
ffmpeg -i video_mudo.mp4 -i fx.wav -map 0:v:0 -map 1:a:0 -c:v copy -c:a aac -b:a 192k -movflags +faststart final.mp4
```

A duração da folha de eventos deve ser a mesma duração do vídeo. Meça o arquivo convertido e inspecione:

```bash
ffprobe -v error -show_entries format=duration,size:stream=codec_type,width,height,r_frame_rate,nb_frames -of json final.mp4
ffmpeg -v error -i final.mp4 -f null -
ffmpeg -i final.mp4 -vn -af volumedetect -f null -
ffmpeg -v error -i input.mp4 -map 0:v:0 -c copy -f md5 -
ffmpeg -v error -i final.mp4 -map 0:v:0 -c copy -f md5 -
```

A igualdade dos dois hashes demonstra que o stream visual não foi alterado. O áudio pode ser recodificado para integrar a mixagem, portanto preserve também a voz original separadamente. Nunca apresente um efeito sintético como gravação do mundo real. Entregue FX em WAV/MP3 separado quando útil.

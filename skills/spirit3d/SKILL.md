---
name: spirit3d
description: Use when the user asks for Spirit3D or photorealistic architectural construction timelapse with realistic workers, equipment, a continuous neighborhood and the Spirit3D local asset library.
---

# Spirit3D — Atualização 1.3.1

Produza vídeos que expliquem uma ideia pelo movimento real dos objetos. Uma sequência de fotos com zoom não é animação 3D. O acabamento é avaliado pelo resultado visual e sonoro, não pela contagem de arquivos.

## 1. Defina a história e a entrega

- Receba tema, referências, duração e formato. Se o usuário pedir somente um prompt, entregue o briefing completo; se pedir vídeo, crie e valide os arquivos reais com as ferramentas disponíveis.
- Observe a linguagem visual das referências, mas use cenas, modelos, personagens, roteiros e sons novos, licenciados ou fornecidos. Não copie projetos arquitetônicos identificáveis nem áudio protegido.
- Para explicações, use pergunta inicial, transformação progressiva e revelação final. Duração sugerida: 60–90 segundos, ajustável ao pedido. Para Shorts/Reels, o padrão é 1080 × 1920, 30 quadros por segundo, formato vertical.
- Se não houver instrução de áudio, defina se o vídeo será silencioso, narrado, com FX ou ambos. Preserve o fluxo do usuário. Não use créditos pagos sem autorização.

## 2. Monte o storyboard antes do render

Crie uma tabela com tempo inicial/final, ação dos objetos, câmera/lente, locução prevista, sons previstos, transição e finalidade de cada cena.

| Tipo | Progressão visual |
|---|---|
| Arquitetura | terreno → dimensões → zoneamento → fundação → paredes → portas/janelas → móveis → fachada → visita → revelação |
| Mecânica | objeto completo → corte/separação → engrenagens ou componentes em ação → consequência → reconstituição; apenas aplicações permitidas |
| Ciência | fenômeno → contexto/escala → ação/reação → visualização explicativa → resposta |
| Narrativa | protagonista/objeto → conflito → ações encadeadas → resolução |

Cada mudança de cena deve trazer informação nova. Para arquitetura, mantenha as proporções do lote, circulação e geometria coerentes. Não apresente o estudo como projeto executivo ou obra aprovada.

Leia [referência Blender](references/blender-motion.md) para geometria, materiais, câmera e render. Para arquitetura e tours de imóveis com realismo, aplique obrigatoriamente o [padrão ArchViz](references/archviz.md): materiais PBR, luz física, reflexos dependentes do ângulo, mobília 3D detalhada e prévias de acabamento antes da renderização longa.

Antes de iniciar uma obra realista com trabalhadores e máquinas, selecione o modo **Construction Live** e aplique o [guia de canteiro em timelapse](references/construction-site.md). Em obras híbridas, use Construction Live durante a execução e montagem em blocos apenas nos trechos explicativos. Faça o storyboard com ator, ferramenta, contato e consequência visual, além dos campos existentes.

## Biblioteca reutilizável e padrão fotográfico

Antes da produção leia [Biblioteca ArchViz](references/asset-library.md). Use os arquivos em `assets/catalogo.json` do [repositório Motion 3D Studio](https://github.com/gleicimarmbc-maker/motion-3d-studio) quando disponíveis. O ZIP da skill é leve e não contém os modelos; obtenha o repositório/pacote de ativos autorizado. Valide licenças, compatibilidade, texturas, escala e articulações. Nunca use formas básicas de aparência de brinquedo como pessoas ou máquinas. Renderize primeiro um quadro fotorrealista vertical em 1080×1920 com bairro, céu, terreno, materiais e atividade; **pare e aguarde aprovação do usuário**. Só depois teste 5–8 segundos de movimento e aguarde aprovação antes do filme completo. Se faltarem ativos adequados, reporte a limitação; não substitua por maquete.

## 3. Anime de verdade

- Construa o objeto completo e organize peças em grupos e eixos. Faça pisos, paredes, lajes, degraus, caixilhos, móveis ou partes mecânicas aparecerem e encaixarem em ordem lógica.
- Use pivôs corretos, keyframes, crescimento progressivo, curvas Bézier com aceleração/freada, órbita, dolly e câmera alinhada à ação. A câmera revela o objeto, não gira aleatoriamente. Inclua planos gerais e aproximações.
- Materiais e luz com profundidade: madeira, pedra, vidro, metal, terra e água com rugosidade/reflexos e sombras de contato plausíveis. Preserve escala, continuidade e proporções. Evite visual de blocos genéricos, câmera atravessando paredes, peças flutuando e personagens robóticos.
- Planeje uma prévia representativa de 5–8 segundos. Examine movimento real, aparência e continuidade. Corrija falhas antes do render longo.
- Renderize a sequência nativa com checkpoints: 60s × 30 fps = 1.800 quadros; 90s = 2.700. Não use duplicação/interpolação para declarar que renderizou quadros originais.
- Se usar agentes paralelos, estabeleça um só plano de dimensões, eixos, materiais e arquivos para integração. Respeite a quantidade de agentes disponível sem fingir que outros agentes rodaram.

- Em Construction Live, não trate trabalhadores como decoração: use modelos humanos rigados, movimentos de peso/contato, tarefas sincronizadas com a mudança do canteiro e equipamentos articulados em escala. Aprove planos gerais e detalhes em prévia; aplique todos os critérios do guia de canteiro.

## 4. Narração e efeitos sincronizados

**Se o pedido é vídeo sem áudio**, exporte sem stream de áudio. Deixe um roteiro com tempos para a futura dublagem. Para projeto narrado, ajuste as falas à ação e preserve a voz autorizada. Nunca substitua fornecedor, voz ou música contrariando instruções.

**Se o pedido inclui efeitos sonoros**, comece pela ação visível, não por uma trilha genérica. Examine vídeo em sequência de 0,5s (aproxime mais em encaixes rápidos) e construa a folha de eventos:
- Paredes: textura granulada crescente, encaixe de concreto.
- Escadas: cliques de madeira individualmente alinhados aos degraus.
- Pisos e lajes: impactos baixos, secos e curtos.
- Vidros, portas, ferragens: toques brilhantes; trilho/deslizamento.
- Móveis: estalos suaves de madeira e impacto amortecido.
- Piscina: enchimento e respingos como ação; água ambiente leve no passeio.
- Vegetação: folhas/brisa discreta. Luzes: cliques no momento em que acendem.
- Durante tours sem construção, use ambiente discreto e transições sonoras motivadas pela câmera. Não invente encaixes de objetos que já estão parados.

Leia [workflow de FX](references/foley.md) para folha de eventos, geração local original, mixagem e conferência. O script é sintético e estilizado; não substitui foley gravado quando o usuário exige realismo físico absoluto.

## 5. Validação e entrega

1. Em Construction Live, confira primeiro o portão de qualidade de canteiro (atores, contato, máquinas, segurança visual e continuidade). Para projetos ArchViz, aprove todos os itens pertinentes do portão de qualidade da referência antes do render integral; depois confira o vídeo em reprodução: gancho, continuidade, espaço, câmera, movimento, legibilidade e revelação. O espectador deve perceber ação, não slides.
2. Verifique duração, resolução, FPS, quadros decodificados, áudio previsto, níveis e erros de decodificação. Use `python3 scripts/check_video.py VIDEO.mp4 --duration 60 --silent` para vídeo sem áudio (omita `--silent` se houver áudio); ajuste parâmetros ao briefing.
3. Ao editar somente áudio, copie o stream de vídeo original com FFmpeg, sem recodificar. Compare hash do stream de vídeo e verifique a nova duração e a faixa de áudio. Faça cópia mobile separada se útil, identificada como prévia.
4. Entregue MP4 final, projeto editável quando disponível, roteiro/folha de eventos e relatório de validação. Para arquivos grandes, disponibilize o original por meio autorizado. Nunca afirme publicação ou render completo sem confirmação. Criação e publicação são ações diferentes.

Não garanta desempenho nas redes sociais. Informe limitações de render, modelo, licença e disponibilidade de ferramentas com honestidade.

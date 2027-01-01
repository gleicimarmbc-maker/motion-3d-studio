# Spirit3D

Anteriormente Motion 3D Studio. A nova skill tem identificador independente `spirit3d`; o endereço do repositório e os ZIPs anteriores continuam disponíveis para os projetos existentes.

Skill de criação de animações 3D originais, motion design cinematográfico, visualizações arquitetônicas e efeitos sonoros sincronizados com os movimentos dos objetos.

**Download gratuito (v1.3.1):** [Spirit3D_Skill_v1.3.1.zip](Spirit3D_Skill_v1.3.1.zip?raw=true) · [Biblioteca de ativos](ASSET_LIBRARY.md) · [v1.2](Motion_3D_Studio_Skill_v1.2.zip?raw=true)

[Versão anterior v1.1](Motion_3D_Studio_Skill_v1.1.zip?raw=true) · [v1.0](Motion_3D_Studio_Skill_v1.0.zip?raw=true) · [Padrão ArchViz](ARCHVIZ_STANDARD.md) · [Construction Live](CONSTRUCTION_LIVE.md)

## O que ela faz

- Organiza o briefing, storyboard, câmera, movimentos e continuidade de cenas.
- Orienta construção e animação 3D com Blender, quando disponível.
- Padrão ArchViz: materiais PBR, iluminação global, reflexos e refração, mobília detalhada e inspeção de prévias antes do render final.
- Modo Construction Live: obras em timelapse com operários rigados, ações com contato físico e máquinas articuladas; continuidade de terreno, estados da construção e inspeção de prévias.
- Planeja efeitos sonoros por ação e gera foley sintético original com Python, NumPy e SciPy.
- Ajuda a conferir resolução, duração, quadros, áudio e decodificação com FFmpeg/FFprobe.

A skill é um pacote de instruções e scripts, não um editor 3D, modelo de geração ou aplicativo de vídeo. Ela não fornece acesso automático a ferramentas externas e não garante que qualquer conta tenha recursos de vídeo ou execução de código. Use apenas materiais próprios, licenciados ou fornecidos pelo usuário.

## Instalação no Codex

1. Baixe o ZIP e extraia a pasta **spirit3d**.
2. Em um projeto Codex que suporte skills, copie a pasta inteira para `.agents/skills/spirit3d/` no projeto. Para instalar no escopo do usuário, o diretório documentado é `~/.agents/skills/`.
3. Abra uma nova sessão no projeto e invoque a skill pelo nome, por exemplo:

   > Use $spirit3d para planejar uma animação 3D vertical de 30 segundos mostrando uma maquete arquitetônica sendo montada, com câmera fluida e efeitos sonoros sincronizados.

Consulte a [documentação oficial de skills](https://developers.openai.com/plugins/concepts/skills). A instalação e a invocação podem variar conforme a versão do Codex/ChatGPT Work e os recursos habilitados. Se a sua interface não oferecer skills, você pode ler o `SKILL.md` e usar o conteúdo como briefing em um ambiente compatível.

## Recursos incluídos no ZIP

| Arquivo | Finalidade |
|---|---|
| `SKILL.md` | Workflow principal |
| `blender-motion.md` | Referência de animação, luz e câmera |
| `archviz.md` | Padrão fotorrealista, mobiliário, materiais e controle de qualidade |
| `construction-site.md` | Obras com trabalhadores, máquinas e validação de continuidade |
| `foley.md` | Workflow de efeitos sonoros |
| `example-cues.json` | Exemplo genérico de folha de eventos |
| `render_foley.py` | Geração local de FX originais |
| `check_video.py` | Verificação de vídeo |

Para executar os scripts, use Python 3; a geração local de foley requer NumPy e SciPy e a verificação de vídeo requer FFmpeg/FFprobe no PATH. Consulte as referências e os comandos `--help` antes de executar. Para animação 3D real, é necessário um ambiente de renderização apropriado. O pacote não exige contratar ferramentas pagas, mas o uso opcional de serviços externos pode ter seus próprios custos e limites.

## Versão

1.3.1 — instalação independente, nome interno `spirit3d`; não substitui a skill Motion 3D Studio.

1.3 — Biblioteca local de modelos CC0 e materiais PBR, peças de obra, materiais físicos de água/vidro/metal, vegetação, cenário de bairro e validação por imagem antes da animação. A biblioteca de ativos reside fora do ZIP da skill.

1.2 — Construction Live: timelapse fotorrealista original, trabalhadores com ações e ferramentas, máquinas articuladas, causa e efeito, teste de interação e controle de qualidade. Mantém todos os recursos da 1.1. Não inclui modelos de pessoas/máquinas nem garante render fotorrealista automaticamente.

1.1 — novo padrão ArchViz fotorrealista, com guia de materiais, móveis, iluminação, câmera, prompt reutilizável e portão de qualidade. Mantém a geração de FX e a validação de vídeo da v1.0.

1.0 — pacote de instruções e ferramentas genéricas de motion 3D, sem dados de projetos privados, vídeos, credenciais ou arquivos específicos de clientes.

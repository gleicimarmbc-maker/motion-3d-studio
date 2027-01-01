# Spirit3D — Biblioteca ArchViz / obra viva

A coleção local em `assets/` é um ponto de partida reutilizável para trabalhos 3D. Os arquivos foram baixados de fontes que oferecem CC0 para redistribuição; veja o registro de origem, hash, formato e tamanho em `assets/catalogo.json`. Não implica que todo modelo seja fotorrealista, animado ou pronto para close. Modelos estáticos têm de permanecer estáticos até que sua malha seja separada/rigada, com juntas e movimentos validados.

## Produção: use primeiro os ativos locais

1. Escolha e valide a planta, a escala real e a rua.
2. Leia o catálogo e importe modelos em GLB/glTF no Blender. Mantenha os arquivos externos de texturas do glTF ao lado do modelo. Use o importador nativo, sem executar scripts provenientes de terceiros.
3. Aprove separadamente a geometria, texturas PBR e escala em um quadro renderizado. Trabalhos em close exigem refinamento de roupas, faces, mãos, rodas, ferramentas, vegetação e mobiliário.
4. Para as máquinas, confira malhas e pivôs independentes. Arquivos de malha única são apenas bases para separar elementos, não escavadeiras realmente articuladas. A escavadeira Tevy de grande porte possui componentes nomeados; use em lotes compatíveis, não reduza artificialmente sua escala. O personagem rigado inclui caminhada/corrida; crie movimentos de trabalho específicos com peso e contato, em vez de fazer pedreiros correrem em círculos.
5. Usar materiais de `assets/presets/materials.blend` (água, vidro, aço, espelho, piso) via Append > Material. Adapte iluminação, geometria da água, ondulação e escala. As texturas de terreno e acabamento são mapas PBR; não confunda cor com relevo, normal ou rugosidade.
6. Nunca invente professor, máquina, câmera, iluminação ou material ausente como se estivesse validado. Se não houver ativo adequado, apresente o bloqueio.
7. Valide um quadro Full HD da obra completa. Só após aprovação do usuário teste 5–8 s. Não renderize os 60–90 s até aprovação de aparência e movimento.

## Padrão fotográfico de timelapse

- Câmera fixa em perspectiva humana elevada, a partir da rua ou imóvel vizinho, lente equivalente 24–35 mm; enquadrar horizonte e céu, rua, calçada, muros e casas vizinhas, com leitura do terreno.
- Construir um bairro contínuo: vegetação volumétrica e variada, árvores, gramados, jardins, fachadas com telhados, janelas e portas, postes e calçadas. Evitar plano infinito, maquete isolada e sombras sem origem. Casas genéricas devem ser adaptadas a um bairro brasileiro, sem copiar um imóvel específico.
- Iluminar com céu HDRI ou céu físico, sol coerente e sombras de contato, exposição e balanço de branco calibrados; usar Cycles com denoising quando disponível. Não usar força de luz fixa como garantia de realismo.
- Relevo geométrico do solo, taludes, marcas de pneu e escavação, montes de terra, entulho, brita, tijolos, sacos de cimento, armação, andaimes. Materiais com tamanho real e sem repetição óbvia.
- Animar consequência visual: caçamba movimentada com pivôs, retirada de terra, troca gradual de máquinas, trabalhadores levantam/transportam/aplicam/assentam materiais. Movimentos acelerados com blur temporal moderado; não correr sem propósito. Manter a mesma posição de câmera, casas e lote nos estágios consecutivos.
- Depois da construção, revele interior e fachada com câmera suave, texturas, roupas de cama, decoração, louças, tanque e máquina de lavar, plantas e água quando o programa pedir. Sem legenda automática. A renderização final exige aprovação.

## Licenças e limites

- [Poly Haven](https://polyhaven.com/license): ativos CC0; apenas os arquivos dos ativos, não a identidade visual do site.
- [Mint](https://mint.gg/free-3d-models/collection/building-materials): modelos publicados sob CC0; muitos originam de IA e são estáticos.
- [Grab3D](https://grab3d.com/models/characters/construction-worker/): operário CC0, IA assistida; rig com walk/run.
- [Tevy](https://tevy.dev/models): modelos CC0 com peças separadas conforme o ativo.
- Não redistribua modelos de marketplaces com licença royalty-free que proíba redistribuição isolada. Registre atribuição para futuros itens CC BY. Não autorize serviços pagos automaticamente.

`python3 scripts/validate_assets.py assets` confere integridade dos arquivos catalogados. Importação bem-sucedida não comprova qualidade visual nem movimento.

## Componentes originais

A biblioteca `assets/presets/construction_components.blend` contém coleções marcadas como assets: tela de segurança laranja, telha ondulada metálica, grade, treliça ilustrativa, armadura/coluna ilustrativas, caixote, tijolo maciço, bloco cerâmico vazado (8 furos) e quatro fôrmas desmontáveis ilustrativas de madeira: pilar, viga, fundação e baldrame. São peças para comunicação visual: não são dimensões, detalhamento nem armaduras executivas aprovadas. Texturas são incluídas no .blend.

A vegetação pesada (jacarandá e árvore pequena) está em arquivos ZIP segmentados abaixo de 45 MB cada, preservando os mapas e as malhas originais. Só extraia quando precisar: `python3 scripts/unpack_optional_vegetation.py`. A biblioteca contém opções de palmeiras e vegetação mais leves para o uso normal.

**Verificações realizadas:** integridade de todos os assets principais, importação dos 64 modelos principais no Blender 4.3.2 (incluindo operário rigado, escavadeira de 23 peças, betoneira, casas, lavadora, sofá, carrinho), reabertura dos 13 componentes e 6 materiais e reconstrução dos dois ZIPs de vegetação opcional. Tevy foi convertido de meshopt/KTX2 para uma versão compatível com essa versão do Blender, mantendo os nomes das peças e texturas. Os modelos Mint de maquinaria são estáticos e não devem ser apresentados como articulados até testar sua articulação. Nenhuma cena completa foi renderizada como prova fotorrealista; a validação visual e o teste de movimento continuam obrigatórios.

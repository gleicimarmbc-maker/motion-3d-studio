# Construction Live — canteiro de obras em timelapse cinematográfico

Aplique quando o briefing pedir uma obra acontecendo de verdade, operários, máquinas, ferramentas e aparência de filmagem real. O objetivo é uma visualização arquitetônica original de construção em progresso, não uma simulação estrutural certificada, instrução de operação de máquinas ou filmagem de uma obra real. Preserve o modo de montagem em blocos para explicações conceituais e tours. No modo Construction Live, a mudança visível deve ter causa na ação dos trabalhadores ou equipamentos; no híbrido, separe claramente a montagem ilustrativa da obra observacional.

## 1. Defina continuidade antes de produzir

- Crie uma planta única e modelo final em escala métrica. Identifique o terreno, rua, divisas, acessos, vizinhos, orientação de câmera, todos os cômodos (inclusive sanitários e lavanderia, se pedidos), aberturas e circulação. Confira as medidas, mas não prometa viabilidade legal ou estrutural sem dados locais e profissional habilitado.
- Crie estados incrementais do MESMO modelo: terreno, preparação, fundação ilustrativa, paredes e estrutura, instalações, fechamento, acabamentos, mobiliário e paisagismo. Salve esses estados, sem reconstruir cada cena de forma independente. Posição de muros, ruas, portas, janelas e pavimentos permanece coerente.
- Mantenha uma lista de ativos próprios, fornecidos ou licenciados: personagens rigados, equipamentos articulados, veículos, ferramentas, materiais e elementos do bairro. Registre autoria/licença. Não copie pessoas identificáveis, arquitetura ou áudio de um Reel de referência.
- Se usar vídeo generativo autorizado, forneça quadros de início/fim de um único modelo, câmera e cenário consistentes; revise cada trecho por deriva. Não declare render 3D nativo se a saída for generativa. Não use serviços pagos sem autorização.
- Faça primeiro um teste curto com a maior dificuldade (interação mão/objeto, máquina e consequência visual). Nenhuma renderização longa até o teste passar.

## 2. Storyboard por ação

Cada etapa deve ter: tempo e quadros; estado inicial/final da geometria; câmera; personagens com IDs consistentes; tarefa de cada personagem; ferramenta/máquina com partes móveis; trajetória e ponto de contato; mudança física ou visual correspondente; sequência de sons opcionais. O movimento tem causa, efeito e continuidade.

| Etapa ilustrativa | Operários em cena | Máquinas, objetos e resultado |
|---|---|---|
| Preparação | equipe marca e limpa o lote, recolhe resíduos | miniescavadeira com esteiras, braço e caçamba articulados, terra deslocada apenas onde toca; materiais chegam por acesso disponível |
| Fundação | equipe posiciona formas e armações ilustrativas, acompanha a concretagem | ferramentas, carrinhos e betoneira ou caminhão quando couber; nível do concreto muda durante o preenchimento; cortes deixam claro que etapas e cura foram comprimidas |
| Alvenaria | pedreiro aplica argamassa, pega e assenta tijolo, ajudante abastece | pilhas diminuem, carrinho leva material, paredes crescem em fiadas sincronizadas com a tarefa; nada nasce atravessando pessoas |
| Estrutura e cobertura | equipe instala elementos modelados e vistoria o progresso | ferramenta adequada à escala do projeto, peça guiada até a posição, proteção de borda e áreas isoladas; nada se materializa sob trabalhadores |
| Instalações e acabamento | personagens fazem tarefas visíveis, pintura, instalação de esquadrias e acabamentos | tubulações visíveis somente quando expostas, ferramentas com contato e superfícies respondendo; depois o revestimento aparece |
| Mobiliação, limpeza e jardim | equipe transporta objetos, limpa, planta e rega | carrinhos, caixas, plantas e móveis de verdade; entulho desaparece apenas após recolhimento/avanço de tempo |
| Revelação | obra concluída, equipe e máquinas saíram | percurso arquitetônico, iluminação e materiais fotorrealistas, ambientes completos, visita sem atravessar paredes |

O storyboard não é uma sequência técnica executiva de obra. Fundação, contenções, instalações e segurança reais dependem do local e de projeto profissional. Não inclua etapas perigosas tratadas como instrução. Não mostre pessoas sob carga suspensa, dentro do raio de máquina em movimento ou sem proteção adequada.

## 3. Personagens e equipamentos com movimento crível

### Personagens
- Prefira ativos 3D humanos rigados, com pesos de deformação revisados e proporções humanas. Variações de roupas, pele, rostos e corpos; EPIs coerentes com as ações (capacete, botas e proteção aplicável). Não use bonecos cúbicos, recortes estáticos nem rostos trocando entre quadros.
- Crie ciclos de caminhada, carregar, agachar, levantar, colocar, nivelar e varrer. Use root motion ou velocidade da passada compatível com distância; pés apoiados sem deslizar; centro de massa e mudança de peso ao carregar; IK nas mãos e pés; animação de dedos quando perto da câmera.
- Use sockets/constraints para segurar ferramenta e material. Ex.: trabalhador pega tijolo → mão e tijolo compartilham o movimento → contato com a fiada → solta no momento exato → retorna à pilha. O tijolo permanece assentado; a pilha diminui. Para cenários rápidos, distribua as ações por equipes e por intervalos, sem todos repetirem o mesmo frame.
- Reserve planos fechados só para ativos e interações que aguentem detalhe. Se não houver rig humano adequado, use planos gerais honestos e entregue a limitação; não afirme qualidade fotorrealista.

### Máquinas e ferramentas
- Separe pivôs de esteiras/rodas, giro de torre, braço, caçamba, tambor, carrinho e ferramentas. Articule em hierarquia, preservando o contato com o chão, o material e a velocidade do movimento. Use deformação de solo, partículas moderadas, poeira localizada e sombras coerentes.
- Só coloque equipamento que teria espaço para entrar, sair e trabalhar no lote. Em lote estreito, prefira ferramentas manuais e equipamentos compactos. Não force um caminhão grande dentro da planta.
- Evite travessias de pessoas pelo equipamento e paredes, mudanças de escala, teletransporte, peças soltas, repetição idêntica de movimento, poeira sem causa ou braços dobrando de modo impossível.
- Se for necessário reduzir o custo, instancie geometria repetida, use níveis de detalhe conforme distância e reutilize ciclos com defasagem; mantenha a qualidade dos ativos em primeiro plano.

## 4. Câmera e acabamento realista

- Obra em timelapse: câmera aérea fixa ou deslocamento lento e motivado, enquadramento repetível do lote e entorno. Mostre o antes e as etapas em composição consistente. Alterne poucos planos de detalhe de mãos e ferramentas para dar sensação material. Acelere o avanço das etapas, não os ramos de continuidade: movimento fluido, sem jitter, transições de tempo explícitas.
- Durante tour: dolly/órbita fluida, ângulos humanos e lente coerente; mantenha abertura, iluminação e escala do imóvel. Títulos só quando necessários e conforme briefing.
- Aplique padrão ArchViz, com rugosidade, normais, texturas em escala, microimperfeições em tijolo, concreto, madeira, terra e ferramentas; materiais não recebem o mesmo brilho. Vidros e metais refletem o ambiente real da cena.
- Use luz natural, sombras de contato, céu, cenário urbano e vegetação originais. Com timelapse, faça mudanças de horas/dias por transições naturais sem alterar a direção de câmera ou causar saltos impossíveis da geometria. Nunca garanta que a renderização será indistinguível de vídeo real.
- Se tiver rig e renderer local, use Blender, Cycles quando viável/Eevee na prévia. Teste 5–8 s na resolução de prévia; faça nova amostra de 5–8 s de acabamento. Preservar a sequência nativa e os checkpoints. Não force um render longo se o visual falhar.

## 5. FX por ação — somente se autorizado

Use sons originais ou ativos autorizados. Planeje a mix por ação visível: motor/esteira, escavação/terra, argamassa e tijolo, ferramentas/metal, passos/carrinho, concreto, vidros, porta, mobiliário e jardim. Cada cue acompanha contato, distância, duração e pan. O script local gera aproximações sintéticas; para gravação fotorrealista use sons próprios/licenciados e identifique a origem. Não reproduza áudio de referência. Quando o usuário pedir vídeo mudo, não adicione stream de áudio.

## 6. Portão de qualidade Construction Live

- [ ] Planta, lote, rua e geometria final correspondem ao briefing; áreas de serviço e banheiros não somem em transições.
- [ ] Cada trecho de obra contém ação observável de pelo menos um trabalhador ou equipamento; o resultado muda em sincronia; nenhuma montagem mágica dentro do modo Live.
- [ ] Operários têm anatomia coerente, EPI adequado e movimentos com apoio, contato, peso e ferramenta vinculada; não flutuam nem deslizam.
- [ ] Máquinas com pivôs corretos, movimento plausível, acesso e escala compatíveis. Zona de ação separada das pessoas.
- [ ] Materiais, luz, poeira, sombras e cenário têm continuidade; sem objetos atravessando sólidos, deformações ou saltos de identidade.
- [ ] Teste de 5–8 s reproduzido e inspecionado em velocidade normal; falhas corrigidas antes do render.
- [ ] A entrega final passou por inspeção de todas as cenas e verificação técnica (MP4, FPS, resolução, duração, áudio conforme pedido). Relate o que foi realmente verificado.
- [ ] Entregue planta/estado final, roteiro por ação, projeto editável quando disponível, MP4 original HD e, quando solicitado, FX/locução separados. Nada publicado automaticamente.

## Prompt reutilizável

> Ative Construction Live em um vídeo arquitetônico original. Construa uma única planta coerente em escala e modele os estados progressivos do terreno ao imóvel pronto. Use uma câmera aérea estável durante o timelapse e planos curtos de detalhe. Distribua operários humanos rigados, com EPIs e ações manuais reais; máquinas proporcionais ao terreno, com partes articuladas. Cada ação deve modificar a geometria ou material em sincronia: mão pega e assenta tijolo, caçamba desloca terra, equipe instala esquadrias, objetos são carregados. Evite teletransporte, deslize dos pés, interpenetrações e bonecos de papelão. Aplique PBR, reflexos, luz natural, sombras e cenário coerente. Valide uma prévia de 5–8 s antes do render, mantenha as dimensões e continuidade. Use montagem acelerada conceitual ou bloco a bloco apenas nos trechos claramente explicativos. Entregue no formato pedido, pelo fluxo local quando viável; não gaste créditos, não publique e não adicione audio se não autorizado.

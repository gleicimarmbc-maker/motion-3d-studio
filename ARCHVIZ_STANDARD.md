# Padrão ArchViz fotorrealista — interiores e exteriores

Use este padrão quando o objetivo for um tour de imóvel, construção animada ou visualização arquitetônica com aparência de filmagem real. É um requisito de acabamento, não uma certificação estrutural. Preserve a planta e a escala; não reproduza um projeto imobiliário identificável de terceiros.

## 1. Cena completa antes de animar

Monte primeiro o estado final em metros: paredes com espessura, aberturas, esquadrias, ambientes, eletrodomésticos, móveis, vegetação e terreno. Valide as proporções com elementos de escala conhecida. Use componentes modelados em 3D, originais ou com licença compatível (por exemplo, CC0), documentando suas origens. Use materiais procedurais e ativos locais se não houver acesso autorizado a bibliotecas; não compre ativos, créditos ou renderização sem aprovação.

### Mobília: geometria, não caixas decoradas

| Objeto | Geometria e acabamento |
|---|---|
| Sofá e poltrona | Estofados arredondados com costuras, almofadas separadas, compressão e tecido com microtextura. |
| Cama | Base, cabeceira, colchão, travesseiros e roupa de cama com dobras; simulação de tecido quando útil. |
| Mesa e cadeira | Tampo espesso, pernas e junções reais, bordas arredondadas com bevel. |
| Armários e cozinha | Portas e gavetas separadas, folgas, puxadores, cuba, torneira, eletrodomésticos, bancada com espessura. |
| Cortinas e plantas | Tecido com pregas e espessura apropriada, folhas/troncos com variação orgânica. |
| Oficina e outros espaços | Ferramentas, bancadas, equipamentos e veículos com geometria coerente e materiais próprios. |

Modelagem de alto detalhe, bevel e subdivisão de superfície onde fizer sentido; cubos simples só para blockout ou peças realmente prismáticas. Não deixe móveis com aparência de papelão, plástico artificial ou cartões planos.

## 2. Materiais físicos e efeito espelhado

Use PBR (physically based rendering) com Principled BSDF, UVs ou coordenadas consistentes, texturas de Base Color, roughness, normal e displacement/bump quando necessário. Texturas de cor em sRGB; mapas de dados como roughness, normal e metallic em Non-Color. Ajuste a repetição em escala real e evite a mesma textura em todas as superfícies. Valores abaixo são pontos de partida, não constantes universais.

| Superfície | Tratamento |
|---|---|
| Vidro | Superfície dielétrica, metallic 0, baixa roughness, transmissão alta, IOR aproximadamente 1,5; espessura coerente, reflexos Fresnel conforme o ângulo. |
| Porcelanato polido | Dielétrico, roughness aproximadamente 0,15–0,30, reflexo suave, juntas discretas e microvariação. |
| Espelho | Superfície refletora com baixa roughness; reflita o espaço real, não uma imagem fixa. |
| Aço/inox polido | Material metálico, roughness ajustada ao grau de polimento; aço escovado pode ter anisotropia. |
| Madeira | Veios em escala real, bump/normal discretos, acabamento acetinado conforme peça. |
| Paredes, tecidos e estofados | Predominantemente difusos, roughness alta, microtextura; tecidos podem usar sheen com moderação. |
| Água de piscina | Dielétrico transmissivo, IOR ~1,333, baixa rugosidade; geometria/normal animadas, refração, reflexo ambiente e fundo visível. |

O efeito espelhado vem da luz, do material e do entorno visível na reflexão. Não aplique brilho igual em todos os materiais; não use um fundo estático para simular reflexos que deveriam se movimentar com a câmera.

## 3. Iluminação e pipeline de render

- Priorize Cycles (path tracing) para o acabamento quando o hardware e o tempo permitirem; use Eevee para prévias rápidas e, se necessário, para o final com recursos de iluminação/reflexão adequados à versão instalada. Não declare que houve ray tracing se o renderer não o executou.
- Combine céu/HDRI licenciado ou iluminação procedural com sol direcional. Posicione luzes internas reais; deixe a luz natural entrar pelas aberturas. Mantenha iluminação indireta, sombras de contato, transparência e refração coerentes. Não exagere na saturação ou na exposição das janelas.
- Use gerenciamento de cor AgX quando disponível, exposição ajustada e balanço de branco coerente. Em Cycles, configure amostragem adaptativa e denoise conservador; confira ruído, manchas e cintilação entre quadros. Teste reflexão e transparência antes da sequência longa.
- Use assets de detalhe seletivamente, instâncias para repetição, texturas dimensionadas ao plano e render por lotes com checkpoints. Qualidade não se resolve apenas aumentando resolução ou amostras. Se houver limitação de recursos, reduza o custo sem substituir o 3D solicitado por imagens estáticas; se o resultado ainda não cumprir a referência, informe a limitação.

## 4. Direção de câmera e movimento

Faça a revelação progressiva do lote até o imóvel pronto e alterne vista aérea, detalhe e tour. Internamente, prefira altura aproximada dos olhos, lentes 24–35 mm como ponto de partida, curvas Bézier e transições suaves. Preserve continuidade espacial, paralaxe, linhas verticais e distância dos móveis. Use profundidade de campo discreta: o espectador deve enxergar os materiais. Anime água, cortinas ou folhas quando motivado; não force movimento decorativo.

## 5. Portão de qualidade antes do render final

Renderize quadros representativos e uma prévia de 5–8 segundos com câmera em movimento. Quando existirem, inclua quarto, cozinha e piscina (ou detalhes equivalentes do projeto). Em cada amostra, inspecione:

- [ ] Geometria reconhecível de móveis/equipamentos, bordas, junções, tecidos e dobras.
- [ ] Texturas nítidas e com escala coerente, sem estiramento ou repetição óbvia.
- [ ] Vidros e metais refletem o ambiente de forma coerente com o deslocamento da câmera; vidros transparentes têm espessura/refração plausíveis.
- [ ] Água, madeira, pedra, metal, tecidos e paredes respondem à luz de maneira diferente.
- [ ] A luz entra pelas aberturas e objetos projetam sombras; sem objetos flutuando, clipping ou vazamento de luz grosseiro.
- [ ] Câmera fluida, sem atravessar sólidos, sem modelagem inconsistente e sem flicker.
- [ ] Sem aparência de papelão ou maquete quando o briefing exige fotorealismo.

Se falhar um item pertinente, corrija a cena antes de renderizar todo o vídeo. Verifique a reprodução real e revise todos os planos depois do render. Preserve o formato e fluxo de áudio solicitados: sem áudio e sem legendas quando esse for o briefing; locução/FX são uma etapa separada, se pedida. Não publique automaticamente.

## Prompt reutilizável

> Aplique o padrão ArchViz fotorrealista: modelos 3D detalhados em escala real, materiais PBR com Principled BSDF, reflexos Fresnel, iluminação global e sombras de contato. Use Cycles quando viável e Eevee para prévias. Modele mobília com volume, estofados, costuras, dobras de tecido e bordas suaves; não use caixas como substitutos. Diferencie vidro, porcelanato polido, metal, madeira, tecido e água, com refração da piscina e reflexos do cenário que mudem com a câmera. Faça percurso cinematográfico fluido, sem clipping. Antes do render integral, valide prévias dos ambientes e corrija qualquer aparência artificial. Entregue a resolução, duração, FPS e áudio definidos no briefing, mais projeto editável quando disponível. Use somente recursos autorizados.

## Referências oficiais

- [Principled BSDF — Blender Manual](https://docs.blender.org/manual/en/latest/render/shader_nodes/shader/principled.html)
- [Amostragem Cycles — Blender Manual](https://docs.blender.org/manual/en/latest/render/cycles/render_settings/sampling.html)

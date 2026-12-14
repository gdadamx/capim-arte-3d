# Capiworld · Contrato de arte para objetos de ambiente

Versão 1.1 · 13/12/2026 · Edição autônoma para Codex Cloud · Para a IA ou artista que vai produzir as peças. Este documento funciona sozinho. As imagens do pacote ajudam a calibrar o acabamento.

## 1. O que produzir

Crie uma biblioteca modular original de vegetação baixa, flores, madeira caída e pedras pequenas para o habitat das capivaras. Cada peça precisa funcionar sozinha, girada e em conjunto, vista do alto e na altura do bichinho. O primeiro teste acontece em uma cena de estudo separada.

**A direção aprovada é a Pedra do Sol R34.** Preserve a escala dos detalhes, o desenho irregular das silhuetas e os encontros entre terra, rocha e folhas. O estilo é 3D estilizado com textura pixelada, perspectiva livre e proporções naturais. A inspiração visual em Luma Island se limita à leitura de volumes, manchas de cor e distribuição. Modele e pinte os objetos aqui. Não extraia, trace nem redistribua arquivos ou texturas do jogo. Reutilize originais Capiworld identificando a origem.

Ficam fora desta rodada árvores em pé, copas, mata completa, construções, rochedos monumentais, água, cavernas, personagens, simulação, interação e edição do mapa oficial. Pode fazer um tronco caído, um toco ou uma raiz exposta. Trabalhe somente neste repositório privado de arte. Salve as entregas em pastas novas na branch da tarefa. Preserve as referências. Não publique externamente nem altere o projeto principal.

**Escopo de 60 props em 15 famílias.** A seção 8 é a lista de produção. Começar com o lote 1 de nove peças em um trecho de teste de 8 × 8 m. Os lotes seguintes completam 60, incluindo as nove iniciais. Comparar com a ilha antes de multiplicar variantes. Os portes e orçamentos são metas iniciais de arte, ajustáveis após o teste visual. Não são medições de desempenho do jogo.

## 2. Como a peça deve aparecer

- **De cima** deve ser possível distinguir pedra, capim, arbusto e flor sem ler o nome. Desenhe um contorno com um lado cheio, um recuo e uma borda mais baixa. Deixe o chão aparecer em intervalos.
- **De perto** a matéria aparece em poucos planos de valor, manchas médias e grupos de pixels. As quinas recebem luz interrompida. As juntas conservam cor na sombra. As folhas saem de um centro ou de um ramo que sustenta o volume.
- **Na luz** use pedra cinza quente, sombras frias discretas, madeira castanha e verdes que vão do oliva sombreado ao verde-amarelo nas pontas. Flores são o acento. Evite branco puro, preto nas cavidades, friso luminoso uniforme e folhas fluorescentes.
- **Em conjunto** varie o contorno, a altura, a abertura e a inclinação. Girar, esticar ou recolorir a mesma malha conta como instância. Uma variante nova deve ser identificável em silhueta cinza.
- **Na encosta** o paredão alto é rocha exposta. No desnível curto sob as casas há placas parcialmente enterradas, terra e relva que se comunicam com o gramado. Grama nasce no solo acumulado. Deixe as paredes secas sem manchas de musgo. A umidade da margem é um efeito separado por nível de água.

## 3. Fichas de produção

Medidas em metros na escala 1. H é altura aparente acima do apoio, L é largura e C é comprimento. A seção 8 detalha as variantes de cada família. As dimensões finais devem ser medidas no GLB. Triângulos são por peça exportada, incluindo todos os elementos da variante. O intervalo guia o custo, não exige preencher um mínimo. O prefixo identifica a família. O sufixo indica a variante. A seção 8 e o CSV definem a peça e o lote de cada ID, inclusive quando a descrição resumida da família difere.

| ID e família | Formas distintas propostas | Escala | Triângulos alvo | Construção, textura e implantação |
|---|---|---|---|---|
| ARB · Arbusto largo | A cheio, B aberto de um lado, C rasteiro | H 0,45–1,15 · L 1,1–2,6 | 350–1000 | Distribuir leques de folhas sobre 2 ou 3 volumes desiguais. Interior escuro e denso, brotos claros no exterior. Reservar vazios nas laterais. Encaixar em recuos, sem formar cerca ou bola perfeita. |
| SAM · Samambaia | A cheia, B aberta, C ereta, D jovem | H 0,30–1,05 · L 0,55–2,15 | 180–650 | Frondes arqueadas, lâmina dobrada no eixo e folíolos alternados. Novas altas, antigas abertas e pendentes. Variar curvatura e torção. Enraizar em bolsão abrigado. |
| GRA · Grama curta | A rala, B cheia, C penteada | H 0,06–0,19 · L 0,15–0,48 | 9–45 | Lâminas trianguladas com base ocre e pontas em dois verdes. A cobertura pintada liga os tufos. Usar nos bordos do caminho e entre placas. |
| ALT · Capim alto | A arco, B leque, C com espigas | H 0,32–0,78 · L 0,30–0,85 | 30–115 | Misturar folhas dobradas e hastes. Uma ou duas espigas quebram o contorno. Plantar em áreas de pouco passo. Manter visíveis a cabeça da capi e a saída da trilha. |
| FLO · Flores do campo | A brancas, B amarelas baixas, C lilases altas | H 0,12–0,42 · L 0,15–0,47 | 35–160 | Cada módulo tem 2–5 hastes desencontradas, botões e flores em alturas diferentes. Miolo contrastante e pétalas legíveis do alto. Usar em ilhas pequenas com espaços de grama. |
| TUL · Tulipa | A fechada, B entreaberta, C inclinada | H 0,26–0,52 · L 0,12–0,26 | 65–180 | Uma planta por peça. Taça volumétrica com pétalas sobrepostas, interior mais escuro, haste curva e duas folhas longas que se abraçam na base. Vermelho queimado, coral ou amarelo. Reservar para jardins. |
| GIR · Girassol | A maduro, B jovem, C curvado | H 0,85–1,85 · disco 0,19–0,40 | 130–380 | Disco com espessura, miolo em manchas castanhas, pétalas em duas alturas, sépalas atrás e folhas largas. Variar direção da cabeça. Extrair uma silhueta boa de perfil. Usar em grupos pequenos perto das casas. |
| ERV · Erva de folha larga | A roseta, B folhas pendentes | H 0,15–0,43 · L 0,32–0,80 | 40–135 | Folhas largas com nervura deslocada e algumas bordas mordidas. Fazer a transição entre samambaia, chão e pedras. |
| JUN · Junco | A folhas, B haste com inflorescência | H 0,45–1,02 · L 0,26–0,66 | 30–110 | Feixes esguios com bases reunidas e topo irregular. Mancha de terra na raiz. Usar só na beirada rasa ou brejo, sem água incorporada. |
| TRO · Tronco caído | A quebrado, B bifurcado, C seco com casca solta | C 1,1–3,2 · diâmetro 0,20–0,55 | 160–540 | Afilamento, seção assimétrica, duas áreas reais de apoio, madeira clara no corte, anéis incompletos e casca longitudinal. Apoiar ao longo do terreno, fora da trilha. |
| TOC · Toco | A serrado, B partido | H 0,20–0,63 · L 0,35–0,83 | 110–340 | Base alargada, 2–4 arranques de raiz, corte oblíquo e cerne deslocado. Enterrar a base. Evitar cilindro regular. |
| GAL · Galho seco | A forquilha, B curvo, C lascado | C 0,35–1,20 | 15–85 | Ponta fina, um nó ou lasca. Colocar junto ao tronco ou em depressão. Peça de composição sem copa. |
| PED · Pedra pequena | A laje, B cunha, C arredondada, D partida | H 0,09–0,56 · L 0,28–1,18 | 44–220 | Massa assimétrica com 1–3 planos dominantes, biséis desiguais e uma fratura parcial quando couber. Enterrar a base. Assentar com a inclinação do afloramento vizinho. |
| SEI · Seixos | A grupo achatado, B grupo alongado, C seixo único | L individual 0,05–0,24 · grupo até 0,65 | 12–100 | Agrupar 2–5 formas com uma dominante ou fornecer uma peça solta. Desgaste claro só nos planos expostos. Usar em depósitos junto ao sopé. |
| FOL · Folhas secas | A leque, B folhas soltas | L 0,12–0,48 | 6–42 | 2–6 folhas dobradas com tons de palha e cobre, alguns recortes. Apoiar sem flutuação ou sobreposição coplanar. Usar junto à madeira. |

## 4. Receita de textura e geometria

### Pedra e madeira

1. Bloquear na medida final, aplicar escala e escolher os planos grandes em cinza. Esculpir quinas que alteram a silhueta. Reservar a textura para riscos menores. Em troncos, orientar os veios ao longo do eixo e abrir UV separada para os cortes.
2. Ajustar a UV com uma régua de 1 m. A P05 da ilha usa **29 texels por metro**. Adotar 26–32 nas faces principais de pedra. Para madeira, começar na mesma faixa e reservar mais detalhe para o corte quando necessário. Manter quadrado o padrão de teste nas faces horizontal, inclinada e vertical. Em um trecho de 0,5 m devem caber cerca de 14–15 texels de pedra. Corrigir também a escala das manchas. Aumentar apenas o tamanho do PNG mantém o desenho esticado.
3. Pintar uma base por plano, manchas quebradas de 20–60 cm e lascas menores de 1–4 texels. Trabalhar em coordenadas 3D ou atravessar manualmente as costuras. Começar a pedra seca perto de RGB (125, 121, 114) em sRGB e testar em luz neutra e em luz externa aproximada, com as imagens da ilha ao lado. Misturar a orientação da face com uma variação de valor discreta. Usar ruído agrupado em poucos tons. Preservar áreas de descanso visual.
4. Derivar concavidade e convexidade da geometria ou pintar à mão sobre as quinas reais. Luz descontínua em arestas expostas, sombra curta dentro dos vincos, poeira próxima ao solo. Conferir sem luz direta. A oclusão ambiente vai em mapa separado quando necessária. Evitar duplicar a sombra no albedo ou gravar um sol permanente.
5. Criar um atlas por família quando houver compartilhamento. Extrudar a cor para fora das ilhas, com margem inicial de 8 px por lado em mapas de pedra e madeira. Para seixos minúsculos, compartilhar amostras de paleta ou atlas de pedra. Evitar uma textura grande por pedrinha. Normal em espaço tangente com Y positivo, dados lineares, relevo sutil. Rugosidade inicial da pedra 0,93, metalicidade 0. A faixa de água pertence ao cenário.

### Folhagem e flores

1. Desenhar agrupamentos de folhas em pixels na resolução de trabalho. Definir silhueta, verde médio, sombra da base e 1–2 acentos de luz. Evitar degradê borrado. O verde do arbusto pode ser mais frio por dentro e mais amarelo no topo. Cor e valor variam com o crescimento.
2. Curvar as lâminas em 3D. Usar cartões recortados para folíolos e conjuntos de folhas, com o verso visível. As plantas precisam manter volume ao girar a câmera. Para flores grandes, modelar o cálice, o perfil do disco e o verso. Evitar uma foto plana virada para a câmera.
3. Referências internas medidas na R34 — samambaias com quatro faixas de 32 × 128 num atlas 128 × 128, 7 segmentos ao longo de cada fronde e 3 pontos por seção. Arbusto com quatro recortes em 128 × 32, 227 cartões curvos no modelo de referência. Aproveitar essa escala visual. Plantas recortadas têm sua própria resolução, independente dos 29 texels/m das pedras.
4. Preencher o RGB transparente com a cor da borda e reservar espaço entre recortes. Cor em sRGB, opacidade no alfa. No GLB novo declarar alphaMode MASK e alphaCutoff conforme a peça. Usar recorte binário, material de duas faces e teste de alfa inicial 0,42 para arbustos e 0,46 para samambaias. Testar outras folhas perto de 0,45. Revisar mipmaps de longe. Se a folha sumir, corrigir a espessura da arte e a cobertura do alfa. Evitar transparência ordenada sobreposta.
5. No Three.js, ampliar com `NearestFilter` e reduzir com `NearestMipmapNearestFilter`. Equivalentes glTF 9728 e 9984. Usar `COLOR_0` para modulação de cor e sombra da raiz quando necessário. Preservar o alfa para recorte. Vento é opcional e fica fora da primeira entrega. Testar com o leitor real do GLB, inclusive sem shader personalizado.

## 5. Encaixe e composição

- Unidade de trabalho de 1 m. No visualizador e GLB, Y para cima e XZ no chão. No Blender, Z para cima. Converter (X, altura, Z) do mapa em (X, −Z, altura) no Blender, deixando o exportador converter de volta uma única vez. Raiz do GLB em (0,0,0), escala 1, rotação aplicada. Comprimento dos troncos em +X e face principal de uma flor inclinada em +Z no GLB.
- Pivô de plantas no centro das raízes, de pedra ou toco na linha de implantação, de galho ou tronco no meio dos dois apoios. Medir e declarar quanto existe abaixo do plano de apoio. O pivô fica na superfície. Aplicar a profundidade de encaixe uma única vez. Testar uma superfície plana e uma inclinada a 20°. Plantas crescem predominantemente para cima. Partes inclinadas seguem o terreno.
- Capi de referência no passeio local com cerca de 1,14 m de comprimento e 0,89 m de altura. Construir um gabarito nessas dimensões. A capivara não faz parte do pacote. Na prévia, deixar corredor livre de 1,5 m para cada lado do eixo da trilha, inclusive a projeção dos arbustos. Medida de teste do setor das casas, sem criar uma regra global de navegação.
- Pintar a base de terra e grama antes de colocar tufos. Variar densidade por manchas contínuas de solo e por distância do passo. Misturar manchas de grama baixa, capim alto ao fundo e flores em pequenos grupos deslocados. Arbustos largos em recessos. Em uma curva deixar pelo menos uma lateral aberta para acompanhar a capivara. Evitar tapete uniforme, fileira de vasos, grama sobre parede e cascalho espalhado ao acaso.
- A biblioteca é visual. Grama, folhas, flores, seixos e galhos não criam obstáculos nesta fase. Para tronco, toco ou pedra de maior porte, registrar o espaço ocupado para futura avaliação. Não alterar colisão, rotas, visão das IAs, recursos do pasto ou regras sazonais.

## 6. Entrega para cada família

Manter as fontes novas em `world/fontes/<familia>/` e os modelos em `world/modelos/<familia>/`. Usar nomes curtos sem acentos. Guardar ensaios e versões anteriores fora do pacote ativo. Crie esses diretórios na raiz deste repositório. Eles são destinos de saída.

- Um GLB autossuficiente por variante, por exemplo `PED_A.glb`, sem luz, câmera, chão ou referência embutidos. Um material por peça como alvo, até dois quando precisar separar opaco e recorte. Compartilhar geometria e materiais entre instâncias na cena de teste.
- Fonte editável da família em Blender com objetos separados e imagens empacotadas. Entregar também os scripts, sementes e parâmetros caso haja geração procedural. Para uma peça produzida em Three.js, incluir gerador editável e exportar GLB para conferência. Gerar um Blender reaberto e conferido a partir dele, sem perder o gerador.
- PNGs originais e mapas usados, miniatura e `catalogo.json` conforme o exemplo do pacote. Um README de até seis linhas por família com nome, variações, escala, prévia, origem e ressalvas. O catálogo registra as dimensões reais e a caixa ocupada. É metadado de arte, sem dependência da API do jogo.
- Prancha do conjunto em luz neutra e no cenário de teste, planilha de custos ou catálogo com as medições, e uma nota curta com o pior ângulo e o que falta. Entregar referências e licenças de qualquer insumo externo autorizado. Não publicar o material.

## 7. Como aprovar ou devolver

| Prova | O que precisa aparecer | Devolver para ajuste se houver |
|---|---|---|
| Forma | Frente, perfil, costas, vista superior e três-quartos, com e sem cor | Forma plana, simetria mecânica ou variante que só mudou de escala |
| Textura | Close sem pós-processamento e comparação lado a lado com as imagens da R34, aproximando distância e iluminação e declarando diferenças | Borrão, pixel esticado, linha de atlas, friso uniforme, halo ou textura escorregando |
| Contato | Peça em chão plano e inclinado, raízes e sombras conferidas em câmera baixa | Raiz no ar, base atravessando a folha, tronco em um apoio só, superfície piscando |
| Leitura | Vista a 0,83 m do piso, vista alta e passagem do gabarito ao longo da trilha | Capi escondida, saída bloqueada, pétalas invisíveis de lado ou vegetação igual em todo lugar |
| Repetição | Grupo de 12 instâncias da mesma família, de perto e de longe | Padrão de carimbo, transparência pesada, cintilação ou material criado por instância |
| Arquivo | Reabrir o GLB em Three.js e Blender. Conferir caixa, escala, UV, normais, materiais, textura e alfa | Dependência de arquivo perdido, face invertida, triângulo degenerado ou divergência entre a prévia e o arquivo entregue |

Se um teste não foi executado, registrar como pendente. Aprovação técnica e aprovação visual são separadas. A palavra final da direção de arte é do usuário.

## Referências que acompanham este contrato

Dentro de `referencias/`, ver `ilha.png` para o conjunto, `clareira.png` para a passagem terra–grama–pedra, `samambaias.png` para os três portes grandes e `pedras.png` para volumes isolados. Todas são imagens de estudos do Capiworld. As formas R29 estão em [Samambaia-A.glb](referencias/Samambaia-A.glb), [Samambaia-B.glb](referencias/Samambaia-B.glb) e [Samambaia-C.glb](referencias/Samambaia-C.glb), com o atlas [Folhas.png](referencias/Folhas.png). Importe uma cópia para editar. No piloto, adapte só A. Conserve UV, cor por vértice e desenho das 19 frondes. Exporte SAM_A.glb com o recorte da seção 4 e meça novamente. O arquivo catalogo.exemplo.json descreve a referência antiga.

A R34 é o alvo de arte registrado nas imagens. A régua P05 é uma medida de UV. As revisões posteriores do paredão não substituem esse alvo. Para a cena de teste, crie seu próprio piso e iluminação. A comparação no mapa real fica para integração posterior.

## 8. Lista fechada de produção

Cada linha é um modelo independente com um GLB do mesmo ID. Uma composição de seixos ou folhas conta como uma peça. A extensão é o comprimento para troncos e galhos e a largura total para os demais, incluindo folhas. Alturas partem do chão. Valores de projeto aproximados. O CSV acompanha esta lista.

### Lote 1 · Piloto comum · 9 peças

| ID | Peça | H (m) | Extensão (m) | Forma distintiva | Uso |
|---|---|---|---|---|---|
| ARB_A | Arbusto largo de margem | 0,85 | 1,95 | Duas copas baixas unidas, com um vão lateral | Recuo de barranco |
| SAM_A | Samambaia cheia | 0,91 | 1,63 | 19 frondes em camadas, reaproveitar a forma R29 A | Sombra de afloramento |
| GRA_A | Relva de passagem | 0,07 | 0,21 | Cinco lâminas curtas abertas | Orla de trilha |
| ALT_A | Capim em arco | 0,48 | 0,66 | Folhas externas longas caem de lado | Fundo do pasto |
| FLO_A | Margaridas do campo | 0,21 | 0,32 | Três flores claras com miolo dourado | Mancha de relva |
| TUL_A | Tulipa em botão | 0,31 | 0,15 | Taça fechada e folhas em lança | Jardim das casas |
| GIR_A | Girassol maduro | 1,73 | 0,68 | Disco de 36 cm e folhas alternadas | Fundo do jardim |
| TRO_A | Tronco rompido | 0,42 | 2,45 | Fratura lascada e dois apoios largos | Borda da clareira |
| PED_A | Laje pequena | 0,17 | 0,92 | Topo amplo, uma quina gasta e base enterrada | Pé de patamar |

### Lote 2 · Vegetação e flores do campo · 26 peças

| ID | Peça | H (m) | Extensão (m) | Forma distintiva | Uso |
|---|---|---|---|---|---|
| ARB_B | Arbusto em meia-lua | 0,65 | 1,65 | Centro aberto e braços de alturas diferentes | Contorno de laje |
| ARB_C | Arbusto rasteiro | 0,45 | 2,10 | Ramos horizontais com três pontas salientes | Borda de patamar |
| ARB_D | Moita alta de fundo | 1,15 | 1,70 | Núcleo alto e dois ombros curtos | Fundo de clareira |
| ARB_E | Arbusto pendente | 0,58 | 1,45 | Um lado enraizado e outro em cascata | Beirada de terra |
| SAM_B | Samambaia aberta | 0,76 | 2,08 | 16 frondes em arco baixo, base R29 B | Bolsão largo |
| SAM_C | Samambaia ereta | 1,01 | 1,36 | 21 frondes com miolo alto, base R29 C | Fenda com solo |
| SAM_D | Samambaia jovem | 0,36 | 0,59 | Sete frondes e broto enrolado | Pé de tronco |
| GRA_B | Tufo de pasto | 0,16 | 0,34 | Centro cheio, folhas desiguais | Pasto |
| GRA_C | Grama penteada | 0,13 | 0,42 | Leque inclinado para um lado | Talude suave |
| GRA_D | Grama de fresta | 0,12 | 0,15 | Base estreita e pontas divergentes | Junta com terra |
| GRA_E | Relva de estiagem | 0,18 | 0,39 | Hastes quebradas e folhas curvadas cor de palha | Pasto seco |
| ALT_B | Capim em leque | 0,58 | 0,52 | Folhas verticais com torção | Recuo de pedra |
| ALT_C | Capim com espigas | 0,78 | 0,64 | Duas hastes dominantes e espigas assimétricas | Clareira alta |
| ALT_D | Capim acamado | 0,34 | 0,81 | Meio abatido e borda levantada | Limite do campo |
| FLO_B | Botões amarelos | 0,15 | 0,23 | Cinco hastes curtas e pétalas em copo | Pasto |
| FLO_C | Espigas lilases | 0,41 | 0,27 | Duas hastes verticais com flores por níveis | Orla alta |
| FLO_D | Estrelinhas brancas | 0,12 | 0,39 | Quatro flores baixas em leque | Borda de laje |
| FLO_E | Campânulas azuis | 0,29 | 0,28 | Três sinos pendentes e folhas finas | Recuo sombreado |
| FLO_F | Flor coral silvestre | 0,33 | 0,31 | Duas flores abertas e botão lateral | Clareira |
| ERV_A | Roseta larga | 0,21 | 0,61 | Folhas sobrepostas com centro baixo | Pé de pedra |
| ERV_B | Folhagem pendente | 0,32 | 0,73 | Folhas dobradas além da base | Beirada com solo |
| ERV_C | Erva lanceolada | 0,41 | 0,42 | Miolo compacto e pontas altas | Clareira |
| ERV_D | Trevo de chão | 0,15 | 0,37 | Pequenos leques de três folhas em níveis | Solo de pasto |
| JUN_A | Junco verde | 0,64 | 0,41 | Feixe vertical com pontas abertas | Beira rasa |
| JUN_B | Taboa baixa | 1,00 | 0,54 | Duas inflorescências castanhas desencontradas | Brejo |
| JUN_C | Junco arqueado | 0,53 | 0,63 | Feixe aberto com folhas pendendo para a água | Margem baixa |

### Lote 3 · Jardins, madeira e folhas · 17 peças

| ID | Peça | H (m) | Extensão (m) | Forma distintiva | Uso |
|---|---|---|---|---|---|
| TUL_B | Tulipa aberta | 0,45 | 0,24 | Pétalas afastadas, miolo visível de cima | Jardim da vila |
| TUL_C | Tulipa inclinada | 0,39 | 0,22 | Haste em curva e uma folha caída | Limite do canteiro |
| GIR_B | Girassol jovem | 0,92 | 0,44 | Disco de 20 cm e sépalas salientes | Frente do canteiro |
| GIR_C | Girassol curvado | 1,45 | 0,63 | Disco de 32 cm inclinado e costas visíveis | Lateral do jardim |
| TRO_B | Tronco bifurcado | 0,54 | 2,96 | Forquilha curta e eixo arqueado | Recuo do pasto |
| TRO_C | Tronco descascado | 0,32 | 1,76 | Uma placa de casca destacada e nó exposto | Capim baixo |
| TRO_D | Tronco oco | 0,47 | 1,52 | Cavidade rasa com interior fechado e borda desigual | Solo sombreado |
| TOC_A | Toco serrado | 0,38 | 0,56 | Corte oblíquo e anéis excêntricos | Jardim |
| TOC_B | Toco partido | 0,61 | 0,71 | Três lascas em alturas diferentes | Clareira |
| TOC_C | Toco com raiz | 0,28 | 0,82 | Raiz exposta longa e lateral baixa | Talude |
| GAL_A | Galho em forquilha | 0,12 | 0,83 | Dois braços de comprimentos distintos | Junto a tronco |
| GAL_B | Galho arqueado | 0,14 | 1,08 | Arco raso apoiado nas pontas | Fundo da clareira |
| GAL_C | Graveto lascado | 0,06 | 0,38 | Uma ponta partida e dois nós | Solo seco |
| GAL_D | Ramo arrastado | 0,09 | 0,72 | Cotovelos curtos e ponta lisa | Faixa de depósito |
| FOL_A | Folhas em leque | 0,04 | 0,31 | Três folhas dobradas por cima de um talo | Base de toco |
| FOL_B | Folhas soltas | 0,03 | 0,44 | Cinco recortes espaçados de contorno distinto | Solo seco |
| FOL_C | Folha enrolada | 0,07 | 0,17 | Duas folhas de bordas voltadas para cima | Depressão de terra |

### Lote 4 · Pedras e depósitos · 8 peças

| ID | Peça | H (m) | Extensão (m) | Forma distintiva | Uso |
|---|---|---|---|---|---|
| PED_B | Pedra em cunha | 0,39 | 0,71 | Uma diagonal dominante e ponta truncada | Encontro de blocos |
| PED_C | Matacão baixo | 0,48 | 0,81 | Dorso arredondado com face plana | Limite do pasto |
| PED_D | Pedra partida | 0,46 | 1,08 | Dois planos unidos por fratura real parcial | Sopé |
| PED_E | Lasca de encosta | 0,27 | 0,59 | Placa inclinada com quina quebrada | Descida curta |
| PED_F | Pedra de margem | 0,36 | 0,76 | Base larga, ombro assimétrico e topo polido | Margem sem faixa fixa |
| SEI_A | Seixos achatados | 0,09 | 0,54 | Três discos irregulares sobrepostos | Depósito raso |
| SEI_B | Seixos alongados | 0,13 | 0,62 | Quatro volumes alinhados em leque | Sopé do barranco |
| SEI_C | Seixo solitário | 0,08 | 0,16 | Uma face de apoio e outra gasta | Variação de grupo |

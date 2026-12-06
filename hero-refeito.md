# Hero refeito + ordenação da vitrine + cards menores e linhas — resumo

Data: 2026-12-06. **Sem deploy** — só arquivos locais em `~/workspace/vynel-shop-v2/`.
Arquivos alterados: `index.html`, `assets/css/style.css`, `assets/js/app.js`,
`data/produtos.json` (não alterado — banners já estavam certos), `vercel.json`,
`assets/img/hero-poster.jpg` (substituído), `assets/img/hero-poster-mobile.jpg` (novo).

## 1. Hero refeito — nada cobre a modelo

**Problema:** o hero antigo era uma foto 4/5 com ~78vh de altura e uma caixa
azul-marinho absoluta por cima, cobrindo a modelo inteira no celular.

**Novo hero:**
- **Mobile (< 768px):** foto em cima, altura fixa de 380px, `object-fit: contain`
  (modelo inteira, sem corte) sobre fundo bege `#cfc0ac` (tom médio real das
  bordas da foto, medido por amostragem). O texto vai **abaixo da foto**, num
  bloco navy — nunca sobreposto. Título 26px, subtítulo 14px, link
  "Ver coleção →" com 44px de toque.
- **Tablet (768–1023px):** duas colunas (texto 42% / foto 58%), altura 420px,
  foto com `object-fit: cover` e `object-position: right center` (a modelo está
  no terço direito da foto, então o corte lateral não a atinge).
- **Desktop (1024px+):** duas colunas, altura 520px, painel de texto navy à
  esquerda e foto à direita (~58%). Hero com `max-width: 1440px` centralizado,
  para a foto não esticar demais em telas muito largas e cortar os pés da modelo.
- Textos continuam vindo do catálogo (`data/produtos.json` → `banners`, banner
  ativo): título, subtítulo e destino do CTA. Nenhum texto novo inventado.

**Novas imagens (geradas, estilo editorial COS/Zara, sem texto embutido):**
- `assets/img/hero-poster.jpg` — 1600×1067, 71 KB, JPEG q82 progressivo.
  Modelo de vestido midi creme, corpo inteiro, no terço direito; metade
  esquerda é parede creme vazia (onde entra o painel de texto no desktop).
- `assets/img/hero-poster-mobile.jpg` — 800×1200 (2:3), 54 KB, JPEG q82
  progressivo. Modelo centralizada, corpo inteiro, fundo creme limpo.
- HTML usa `<picture>`: mobile carrega a versão retrato, desktop a paisagem.
- `og:image` continua apontando para `hero-poster.jpg`.
- `vercel.json` ganhou o rewrite `/assets/img/hero-poster-mobile.jpg` →
  `/hero-poster-mobile.jpg` (o rewrite do `hero-poster.jpg` já existia).

**Banner Réveillon:** mantido como está, mas com teto de altura — 160px no
mobile (antes chegava a ~256px em telas de 767px) e 280px no desktop — e texto
menor no mobile (título 19px, CTA 12px) para não estourar a faixa.

## 2. Ordenação da vitrine (`ordenarVitrine` em `assets/js/app.js`)

- **Mais bonitos no topo:** foto em modelo primeiro, depois maior avaliação,
  depois mais vendas.
- **Mais caros à direita:** a lista ordenada é dividida em pares consecutivos e,
  dentro de cada par, o mais barato vai à esquerda e o mais caro à direita.
  Vale no grid de 2 colunas do celular e nas linhas do desktop (cada linha é
  formada por pares).
- Aplicada em: feed "Mais para você", grade "Todos os produtos" (ordem padrão
  "Relevância"), linha "Achadinhos até R$ 50" (8 primeiros da vitrine entre os
  de preço ≤ R$ 50) e linha "Novidades" (8 mais recentes, na ordem da vitrine).
- **Não quebra nada:** os filtros (categoria, ocasião, preço, busca) continuam
  antes da ordenação, e as ordenações manuais do select (menor preço, maior
  preço, avaliação) continuam puras — a vitrine só vale para "Relevância".
- O carrossel "Destaques" mantém a ordem atual (novidades / mais vendidos /
  tendências, pelas pílulas).

## 3. Cards menores e linhas horizontais com rolagem

- **Cards compactos** (agora por CARD, classe `.card-compact`, e não mais por
  grade — antes as regras `.grid-compact .card-*` só valiam dentro de uma
  grade com essa classe): foto 4/5 (~200px de altura no mobile), título 13px,
  preço 15px, padding 8px 10px, categoria oculta, avaliação 12px.
- **Botão voltou aos cards compactos:** antes eles não tinham botão; agora têm
  "Comprar na Shopee" menor (`.btn-mini`, 38px de altura, fonte 13px, largura
  total). No desktop os cards do catálogo têm no máximo 280px de largura
  (grid `repeat(4, minmax(0, 280px))` centralizado).
- **Linhas horizontais:** "Mais para você" (35 cards), "Achadinhos até R$ 50"
  (8 cards) e "Novidades" (8 cards) viraram `.vitrine-linha` — flex com
  `scroll-snap`, arrastar nativo, barra fina dourada e setas ‹ › de 44px
  **visíveis também no mobile**, mais o texto "← Arraste para o lado →".
  Largura do card na linha: 168px (mobile), 220px (tablet), 240px (desktop).
- **"Destaques" continua sendo a primeira vitrine**, logo abaixo do hero e do
  banner Réveillon; seus cards também ficaram compactos.
- **"Todos os produtos" continua em grade** (com filtros/busca/ordenação), mas
  agora com os cards compactos.
- Sem overflow horizontal da página (`body { overflow-x: hidden }` já existia;
  a rolagem acontece só dentro das linhas, com `overscroll-behavior-x: contain`).

## 4. Revisão crítica completa (checklist)

Lidos **inteiros, linha por linha**: `index.html`, `produto.html`,
`assets/css/style.css` e `assets/js/app.js`.

**Verificado e OK:**
- HTML das duas páginas: tags balanceadas, nenhuma tag sem fechar.
- CSS: 301 `{` / 301 `}`, 229 `(` / 229 `)` — balanceado.
- IDs: todos os `getElementById` do inline existem no HTML. No `app.js`, os
  únicos IDs "ausentes" são `cor-selecionada` / `secao-cores` (criados
  dinamicamente por `coresHTML()` na página do produto, com guarda
  `if (!box) return`) e `hero-video` (função `cuidarVideoHero` também tem
  guarda `if (!v) return`) — **não são erros**.
- Funções: após remover strings/comentários, **todas** as chamadas do inline
  resolvem para funções de `app.js` ou definidas no próprio inline
  (`aplicar`, `estadoAtual`, `focarBusca`, `listaDestaques`, `renderDestaques`).
- Imagens: **44 referências** em HTML/JS/JSON — **nenhuma ausente** e **todas
  com rewrite no `vercel.json`**.
- JSON válido; **35/35 produtos** com imagem, preço e link de afiliado
  (`https://s.shopee.com.br/...`).
- `node --check` OK em `app.js` e nos scripts inline das duas páginas.
- Servidor local: home 200, produto 200, CSS 200, JS 200, JSON 200 e
  **todas as 53 imagens de `assets/img/` com 200 (zero 404)**.
- Teste Node com as funções reais do `app.js`: 0 pares com a direita mais
  barata, 0 produtos sem modelo antes de produtos com modelo, em todas as
  listas (Mais para você, Achadinhos, Novidades, catálogo Relevância, vestidos,
  busca "branco", até R$ 30); ordenações manuais continuam puras.

**Erros encontrados e CORRIGIDOS (não entregues como limitação):**
1. **Fundo do hero mobile errado:** `.hero-media` estava com `#efe9df`, mas as
   bordas reais da foto são `#cfc0ac` (média medida por amostragem) — as barras
   laterais do `contain` ficariam visíveis. Corrigido para `#cfc0ac`.
2. **Regras de card compacto presas à grade:** `.grid-compact .card-*` não se
   aplicava ao catálogo (grade simples) nem às linhas. Convertidas para
   `.card-compact .card-*` (por card).
3. **Cards compactos sem botão:** o `cardHTML` omitia o CTA quando
   `opts.compact`. Agora renderiza `.btn-mini` ("Comprar na Shopee", 38px).
4. **Arquivo órfão:** `assets/img/media-generation-banner-reveillon-*.webp`
   (intermediário da geração do banner, sem nenhuma referência) foi removido.
5. **Regra CSS morta removida:** não havia — `cuidarVideoHero` e
   `comModeloPrimeiro` estão definidas mas sem chamada atual (o vídeo do hero
   foi removido e a vitrine usa `ordenarVitrine`). Mantidas como utilitários,
   sem efeito no site.

**Observações (não são erros):**
- 5 fotos antigas sem modelo (`blusa-regata-...jpg`, `calca-legging-...jpg`,
  `short-fitness-...jpg`, `short-saia-...jpg`, `top-cropped-...jpg`) e os 2
  `*-colagem-original.jpg` seguem em disco sem referência no código — são os
  originais substituídos pelas versões em modelo; mantidos como backup e fora
  do deploy (não são concedidos).
- A seção "Por ocasião" continua sendo só links de texto, por desenho.

## 5. O que conferir no celular depois do deploy

1. Hero no celular: foto da modelo **inteira** (cabeça e pés visíveis), sem
   caixa de texto por cima; texto navy **abaixo** da foto; altura total do hero
   bem menor que antes.
2. Hero no desktop: texto à esquerda, foto à direita, modelo inteira.
3. Banner Réveillon: faixa fina (≤ 160px no mobile), texto sem estourar.
4. "Mais para você", "Achadinhos até R$ 50" e "Novidades": linhas que rolam
   para o lado (arrastar e setas), cards pequenos com botão "Comprar na Shopee".
5. "Todos os produtos": grade com cards compactos (máx. 280px no desktop),
   filtros e ordenação funcionando; em "Relevância", os mais bonitos no topo e,
   em cada par, o mais caro à direita.
6. Sem rolagem horizontal da página inteira.

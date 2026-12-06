# Correção de layout — referência E (2026-12-06)

Arquivos locais apenas, sem deploy. Objetivo: deixar a home igual à
referência `layouts/media-generation-acharia-layout-opcao-e-0-21b10504-b81f-4720-b692-2f005ee6f101.webp`.

## O que mudou

### 1. Círculos de categorias — todos os 9 com foto
- 5 fotos novas de produto em modelo (fidelidade conferida visualmente,
  peça idêntica à original, só colocada em modelo; 1344×1792 geradas,
  otimizadas para 900×1200 q85, 63–124 KB):
  - `assets/img/short-fitness-canelado-marrom-modelo.jpg`
  - `assets/img/calca-legging-canelada-vinho-modelo.jpg`
  - `assets/img/short-saia-academia-branco-modelo.jpg`
  - `assets/img/blusa-regata-cut-out-marrom-modelo.jpg`
  - `assets/img/top-cropped-frente-unica-branco-modelo.jpg`
- 5 imagens decorativas de categoria (só ícone do círculo, NÃO são produtos,
  não entram no catálogo; 600×800 q85, 34–77 KB):
  - `assets/img/categoria-conjuntos.jpg`, `categoria-saias.jpg`,
    `categoria-bolsas.jpg`, `categoria-calcados.jpg`, `categoria-acessorios.jpg`
- Blusas usa a foto em modelo da regata marrom; Calças usa a pantalona
  (foto em modelo); Vestidos e Achadinhos usam foto em modelo de produto.
- `data/produtos.json`: os 5 produtos apontam para `imagem_local` nova e
  `foto_modelo: true`. Agora **20/20 produtos têm foto em modelo**.
- Pantalona: reaplicada a correção — `imagem` nova
  (`br-11134207-81z1k-mg76rg2cd98ndb`), `imagem_local`
  `assets/img/calca-pantalona-duna.jpg`, `foto_modelo: true`.
- Fotos antigas flat continuam em `assets/img/` como reserva (não são mais
  referenciadas pelo JSON).

### 2. Header
- Logo `ACHARIA` em caixa alta, serifada dourada (index.html e produto.html,
  mobile e desktop).
- Ícone de sacola ao lado da lupa, com contador de itens salvos
  (`data-contador-sacola`, escondido quando vazio). Abre o painel Sacola.

### 3. Hero
- Caixa navy no canto inferior esquerdo: selo dourado + título serifado
  branco + subtítulo + link `Ver coleção →` (dourado) dentro da caixa.
  Título/subtítulo/destino continuam vindo do banner ativo do catálogo.
  Foto do hero e banner de Réveillon mantidos.

### 4. Pills de Destaques
- Terceira pill renomeada para `Tendências Outono`. As três continuam funcionais.

### 5. Feed "Mais para você" + navegação inferior
- Cards compactos com coração no canto superior direito (44×44px).
  Favorito salvo em `localStorage` (`acharia_favoritos`).
- Bottom nav com os 5 itens da referência: **Home** (volta ao topo),
  **Buscar** (foca a busca), **Favoritos** (painel com só os favoritos;
  vazio mostra "Você ainda não favoritou nada"), **Sacola** (painel com os
  produtos em que a pessoa clicou em "Quero esse achadinho" — id gravado em
  `localStorage` `acharia_sacola` antes de abrir a Shopee; lista com foto,
  preço e botão "Ver na Shopee"; botão "Limpar sacola") e **Perfil**
  (painel com sobre a Acharia, como funciona e o aviso de afiliado).
- Painel inferior (bottom sheet) com fechar por ✕, por toque fora e por Esc.
- Mesma navegação aplicada em `produto.html` (Home volta para a home;
  Buscar foca a busca da página; Favoritos/Sacola/Perfil abrem o painel
  na própria página). Links diretos: `index.html#buscar | #favoritos |
  #sacola | #perfil`.
- Corações também aparecem nos cards de "Combina com" e "Você também pode
  gostar" da página de produto (mesmo `cardHTML`).

### 6. Mobile-first (360px) e qualidade das imagens
- Alvos de toque ≥ 44px: botões do header, pills (44px), coração (44px),
  bottom nav (56px), swatches de cor (36px), botões do carrossel (44px).
- Sem overflow horizontal: nenhuma largura fixa acima de 360px fora de
  `max-width`; grade de categorias 4 colunas com círculo de 72px no mobile
  (76px no tablet+); `body` com `overflow-x: hidden`; carrossel com
  `overscroll-behavior-x: contain` e arraste de dedo (scroll-snap).
- Imagens otimizadas para 4G sem perder nitidez: fotos de produto locais
  redimensionadas para no máx. 900px de largura, JPEG q85 progressivo
  (21–209 KB); banner Réveillon 900×300, 38 KB; hero-poster mantido.
  Todas as imagens geradas foram conferidas visualmente (nítidas, sem
  distorção; peças idênticas às originais).

### 7. vercel.json
- 10 rewrites novos (5 fotos em modelo + 5 ícones de categoria).

## Validação feita (local, sem deploy)
- `node --check` em `assets/js/app.js` e nos scripts inline de index.html e
  produto.html: OK.
- `data/produtos.json` e `vercel.json` válidos; 20 produtos, 20 com
  `foto_modelo: true`, nenhum sem `imagem_local`.
- Servidor local: 200 em home, produto, CSS, JS, JSON e nas 10 imagens novas
  + hero, banner e pantalona.
- Teste funcional em Node (14 asserções, `/tmp/teste-acharia.js`):
  card com coração, favoritar/desfavoritar, sacola com dedupe, painel
  Favoritos vazio com a mensagem exata, favoritos com item, sacola com
  link Shopee, perfil com aviso de afiliado, fechar painel, 9/9
  categorias com foto, nenhum produto sem foto em modelo.
- **Não foi possível renderizar em navegador real aqui** (sem Chromium/
  Playwright neste ambiente): a validação de 360px foi por auditoria
  estática do CSS + matemática das grades. Confirmar visualmente no
  celular após o deploy — ver REGRA nova em MEMORY.md (2026-12-06 02:07):
  após cada deploy, analisar o site ao vivo, conferir erros e corrigir.

## Para o deploy
- Arquivos novos a conceder no Vercel Drop: as 10 imagens acima + os
  arquivos alterados (index.html, produto.html, data/produtos.json,
  vercel.json, assets/css/style.css, assets/js/app.js).
- As fotos flat antigas não precisam ir no deploy (não referenciadas).

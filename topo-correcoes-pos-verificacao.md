# Correções do topo após verificação ao vivo — 2026-12-06

Deploy de origem: `c78433f` (topo novo horizontal + correções das IAs). Nada foi
deployado aqui — só alterado localmente, pronto para o pai subir.

## 1. Fundo do hero azul-marinho → creme (CAUSA ENCONTRADA)

**O que a verificação viu:** lado do texto com fundo azul-marinho escuro e texto
branco; hero com ~525px de altura no desktop.

**Causa real — não era o CSS novo, era CACHE do CSS antigo:**
- O CSS do commit deployado (`c78433f`) já estava certo:
  `.hero { background: var(--cream); }` com `--cream: #FAF7F2`, e
  `.hero-content h1 { color: var(--navy) }`.
- O deploy ANTERIOR (`a185e45`) tinha o hero antigo: `.hero` com
  `background: var(--navy-deep)`, `.hero-content { background: var(--navy) }`
  com h1 branco, e no desktop `.hero-media { height: 420px }` + caixa de texto
  abaixo = ~525px de altura total. **Os 525px e o navy batem exatamente com
  o hero ANTIGO.**
- Ou seja: o navegador da verificação carregou o HTML novo com o `style.css`
  antigo em cache. O link do CSS não tinha nenhum cache-busting
  (`href="assets/css/style.css"`).

**Correções aplicadas:**
- `index.html` e `produto.html`: stylesheet agora é
  `assets/css/style.css?v=2` — força o navegador/CDN a buscar o CSS novo.
- `assets/css/style.css`: creme explicitado também em `.hero-content`
  (`background: var(--cream)`) e repetido nas regras `.hero` do tablet
  (768px) e do desktop (1024px). Cores do texto confirmadas em todos os
  breakpoints: eyebrow dourado, h1 navy, link navy.
- Mesmo que um CSS antigo volte a ser servido por engano, o `?v=2` impede
  que o navegador reuse o arquivo em cache da versão anterior.

## 2. Faixa de confiança no topo — REMOVIDA TOTALMENTE

**Achado:** o trabalho anterior tinha removido só a linha de confiança de
dentro do hero, mas ficou a barra escura no topo da página:
`<div class="announce">Achadinhos verificados · Compra segura na Shopee</div>`
(`index.html`, linha 31) — era ela que a verificação viu.

**Correções aplicadas:**
- `index.html`: `<div class="announce">` removido.
- `produto.html`: removida a barra equivalente
  `<div class="announce">Compra finalizada na Shopee — pagamento seguro por lá</div>`
  (o dono não quer NENHUMA faixa de confiança no topo, em nenhuma página).
- `assets/css/style.css`: regra `.announce` removida junto com o comentário
  "Barra de anúncio".
- Confiança continua existindo onde deve: linha `.footer-trust` no rodapé
  ("★ Avaliação real de quem comprou · Compra segura na Shopee") e, na página
  de produto, o `.trust-micro` junto ao botão + o quadro explicativo
  "Compra segura na Shopee" (não mexidos).

## 3. Altura do hero no desktop — NÃO ERA ERRO, não mexi

- O elemento `.hero` em si, no CSS novo: `height: 420px; max-height: 420px`
  no desktop (380px/420px no tablet, 280px/300px no celular), com
  `overflow: hidden` — não consegue passar de 420px.
- Os ~525px medidos são a altura do hero ANTIGO (foto 420px + caixa navy
  abaixo). Com o CSS novo servido (item 1), a medida volta a 420px.
- Nenhuma alteração feita aqui, conforme a tarefa.

## Não mexido

- Círculos de categorias: continuam acima do hero e sempre visíveis.
- Catálogo intacto vs `HEAD`: 138 produtos, ids, links de afiliado e preços
  idênticos. Campo "Até R$" mostrando 50 (placeholder conhecido) não tocado.
- Ordem do HTML intacta (1. Círculos, 2. Hero, 3. Destaques...).

## Validação

- `node --check` OK (`app.js` e script inline do `index.html`).
- Servidor local: `/`, `index.html`, `produto.html`, `style.css?v=2`,
  `app.js`, `produtos.json`, `hero-poster.jpg`, `hero-poster-mobile.jpg` — todos 200.
- 243 imagens referenciadas conferidas: 242 OK. O único 404 aparente
  (`assets/img/vestido-branco.jpg`) é falso positivo: o caminho só aparece
  dentro de `_documentacao_cores` no `produtos.json` (exemplo da documentação
  do campo `cores`), que nenhum código lê — não é imagem de produto nem é
  carregado pela página. Pré-existente no `HEAD`, não alterado.
- Confirmado no código: zero referências a `announce` em `index.html`,
  `produto.html`, `style.css` e `app.js`; fundo creme em `.hero` e
  `.hero-content` na base, no tablet e no desktop; alturas 280/380/420px.

## Arquivos alterados (3)

- `index.html` (removido `.announce`; CSS com `?v=2`)
- `produto.html` (removido `.announce`; CSS com `?v=2`)
- `assets/css/style.css` (regra `.announce` removida; creme explicitado no
  `.hero-content` e nas media queries do hero)

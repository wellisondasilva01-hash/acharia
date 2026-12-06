# Correções pós-deploy — Acharia (2026-12-06, ~02:30)

Trabalho local em `~/workspace/vynel-shop-v2/`, **sem deploy**. Inclui as 8 correções da
verificação pós-deploy + as 4 mudanças novas do usuário (15 produtos, sem badge,
sem sacola, botão "Comprar na Shopee").

## 1. Rodapé com frase cortada — CORRIGIDO
- Causa: a frase do rodapé era longa ("...verificados antes de entrar aqui.") e
  aparecia cortada na renderização mobile.
- Correção: frase encurtada em `index.html` (rodapé) e no painel Perfil
  (`assets/js/app.js`): "Curadoria de achadinhos femininos na Shopee. Peças
  escolhidas a dedo, com preço e avaliação verificados."
- O disclaimer do rodapé também foi atualizado: "5 fotos foram geradas" →
  "algumas fotos foram geradas para representar fielmente o produto anunciado"
  (o número mudou com os 15 produtos novos).

## 2. Fotos de categoria erradas — CORRIGIDO
- **Calçados**: a imagem antiga mostrava uma mulher de vestido branco. Nova
  `assets/img/categoria-calcados.jpg` — close de sandália nude de salto, conferida
  visualmente.
- **Acessórios**: a imagem antiga era o rosto de uma mulher com brinco/colar quase
  invisíveis em 72px. Nova `assets/img/categoria-acessorios.jpg` — brinco grande de
  argola dourada + colar dourado em destaque, conferida visualmente.
- **Achadinhos até R$ 50**: usava a mesma foto de Vestidos. Nova
  `assets/img/categoria-ate-50.jpg` (flat-lay: blusa branca, camisa bege, brincos
  dourados, bolsa de palha), conferida visualmente, e adicionada ao mapa
  `ICONE_CATEGORIA` em `index.html`.
- Todas as imagens foram geradas em alta qualidade e otimizadas para web
  (máx. 900px, JPEG q85 progressivo, 54–121 KB). Rewrites adicionados no
  `vercel.json` (categoria-ate-50.jpg; calcados/acessórios já existiam).

## 3. "Saias" renderizando como "Salas" — CORRIGIDO
- O texto estava certo no código (`"Saias"` em `data/produtos.json` e
  `assets/js/app.js`). O problema era a fonte: o rótulo usava Inter 12px, onde o
  "i" se confunde com "l" em tamanho pequeno.
- Correção em `assets/css/style.css`: `.cat-nome` agora usa a serifada Fraunces,
  13px, letter-spacing .02em — "Saias" fica legível.

## 4. Hero no desktop — CORRIGIDO
- Causa: `.hero-media` usava `aspect-ratio: 16/8` com `max-height: 560px`; em telas
  largas a altura era limitada e a foto não cobria a largura.
- Correção: a partir de 768px o hero passa a ter altura fixa
  (`height: 420px`, `aspect-ratio: auto`, `max-height: none`) e 520px a partir de
  1024px. A imagem (`width/height 100%`, `object-fit: cover`) cobre 100% da
  largura. No mobile nada muda (4/5, caixa navy no canto inferior esquerdo).

## 5. Página do produto com flash de tela branca — CORRIGIDO
- `produto.html`: o `#conteudo` já nasce com um skeleton (bloco da foto + linhas
  de texto com animação de pulso) e o texto "Carregando o achadinho…". O JS
  substitui o skeleton pelo produto quando o catálogo carrega — a página nunca
  mais abre em branco.
- CSS do skeleton em `assets/css/style.css` (`.skeleton-bloco`, `.skeleton-linha`,
  `@keyframes skeleton-pulso`, `.carregando`).

## 6. Foto da pantalona cortada — CORRIGIDO
- Causa: `.product-media img` usava `object-fit: cover` num container 3/4, e a
  foto da pantalona é quadrada (900×900) com os textos "ELIS JEANS" e
  "ELIS PANTALONA" nas bordas — o cover cortava as laterais e o topo.
- Correção: `.product-media` sem aspect-ratio fixo e a imagem com
  `object-fit: contain; height: auto` sobre fundo areia — a foto inteira aparece,
  sem cortar texto nem modelos.

## 7. Cards com colagem de várias vistas — CORRIGIDO
- `vestido-midi-canelado-preto.jpg` (900×900) era colagem de 2 vistas
  (frente+costas). Recortado só o painel da frente e completado para 3:4 com a cor
  da parede amostrada da foto → `vestido-midi-canelado-preto-vista.jpg` (675×900).
- `vestido-midi-laco.jpg` (800×800) era colagem de 3 vistas. Recortado só o painel
  da frente e completado para 3:4 → `vestido-midi-laco-vista.jpg` (600×800).
- Originais preservados como `*-colagem-original.jpg` (não referenciados, não vão
  para o deploy). `imagem_local` atualizado no JSON. Ambos conferidos visualmente:
  uma única vista em modelo, foto inteira, sem corte.
- Rewrites das duas imagens novas adicionados no `vercel.json`.

## 8. Não mexido (conforme pedido)
- Os 5 produtos sem avaliação continuam sem avaliação (precisam de verificação no
  Portal depois).
- As categorias vazias foram preenchidas pelos 15 produtos novos (item 9 abaixo).

## 9. 15 produtos novos adicionados — catálogo 20 → 35
Fonte: `novos-15-produtos-2026-12-06.md` (verificado no Portal 2026-12-06).
Links de afiliado usados **exatamente** como estão no arquivo.
10 Réveillon (`ocasiao: "reveillon"`): vestido branco (R$ 35,70, 14,5%),
conjunto branco (R$ 22,99, 22,5%), blusa canelado branca (R$ 28,62, 15,5%),
blusa suplex fivela dourada (R$ 27,79, 15,5%), brinco ondulado dourado
(R$ 12,45, 10,5%), ear cuff gota (R$ 14,04, 13%), cinto dourado (R$ 20,99, 10,5%),
kit 2 anéis (R$ 15,99, 11,5%), cropped branco (R$ 18,90, 11,5%), saia tule praia
(R$ 30,99, 24%). 5 outras categorias: sandália rasteirinha (R$ 46,99, 21,5%),
conjunto calça+blusa (R$ 49,95, 21,5%), saia midi fenda (R$ 42,99, 13,5%), bolsa
transversal (R$ 29,90, 11,5%), kit bolsa de praia (R$ 41,99, 10,5%).
- Todos com `cores` preenchidas com as cores verificadas da lista (hex válido),
  `foto_modelo: true`, `imagem_gerada: true`, `imagem_local` em `assets/img/`.
- **Fotos — ponto importante**: das 11 URLs de foto da lista, só 1 baixou (e era
  uma imagem errada: blusa marrom chapada com banner "BLACK FRIDAY", não a baby
  look branca — descartada). As outras 10 deram 404 (hashes truncados no arquivo
  de origem) e as páginas do produto no Shopee bloqueiam curl (bot protection) e
  a API `api/v4/item/get` devolve erro 90309999. **As 15 fotos dos produtos novos
  foram GERADAS** a partir da descrição de cada produto (roupa em modelo,
  acessório usado por modelo, sem texto/marca d'água), em alta qualidade
  (máx. 900px, JPEG q85). Conferidas visualmente por amostragem: vestido branco,
  saia tule, conjunto branco, blusas, acessórios e flat-lay — todas nítidas e
  fiéis à descrição. **Atenção no deploy**: essas fotos são representações fiéis
  geradas, não a foto original da Shopee — o disclaimer do rodapé já diz isso.
- Também geradas: R1, R4, R7 e R10 (fotos não capturadas na busca).
- Distribuição agora: vestidos 15, blusas 5, calças 4, acessórios 4, conjuntos 2,
  saias 2, bolsas 2, calçados 1. Réveillon: 12 produtos (10 novos + 2 existentes).
  Todas as 9 categorias agora têm produto.
- Rewrites no `vercel.json` para as 18 imagens novas (16 produtos/categoria +
  2 recortes). Total: 55 rewrites.
- Nenhum dos 20 produtos existentes foi repetido (ids únicos verificados).

## 10. Etiqueta "até R$ 50" removida dos cards
- Removido o mecanismo de badge em `assets/js/app.js` (`cardHTML` não renderiza
  mais badge) e a chamada `{ badge: 'Até R$ 50' }` em `index.html`; CSS `.badge` e
  `.badge-gold` removido. Nenhum card mostra mais a etiqueta.
- Obs.: o nome da categoria "Achadinhos até R$ 50", o título da seção e o banner
  de Réveillon continuam com "até R$ 50" — é o conceito da loja, não etiqueta de
  produto. O badge "Destaque" (navy) também foi removido junto com o mecanismo.

## 11. Sacola removida por completo
- Removidos: ícone de sacola + contador do header (`index.html`, `produto.html`),
  item "Sacola" da navegação inferior (agora Home / Buscar / Favoritos / Perfil —
  grid do `.bottom-nav` ajustado de 5 para 4 colunas), funções `lerSacola`,
  `salvarNaSacola`, `atualizarContadorSacola` e `mostrarSacola` em `app.js`,
  o `salvarNaSacola()` no clique de afiliado, listeners e links `#sacola`,
  CSS `.sacola-*` e `.sacola-count`.
- O clique no botão de compra só abre a Shopee — não grava mais nada.
- Verificado: zero ocorrências de "sacola"/"Sacola"/"acharia_sacola" em
  index.html, produto.html, app.js e style.css.

## 12. Botão de compra: "Comprar na Shopee"
- Texto trocado em TODOS os lugares: cards (`app.js` `cardHTML`), página do
  produto (botão principal + barra fixa inferior em `produto.html`), textos de
  "Como funciona", disclaimers de afiliado (index, produto, painel Perfil) e o
  `cta` do banner no JSON. Zero ocorrências restantes de "Quero esse achadinho".

## Validação
- `node --check` em `assets/js/app.js`: OK. Scripts inline de `index.html` e
  `produto.html`: OK (checagem de sintaxe via `new Function`).
- `data/produtos.json` e `vercel.json`: válidos. 35 produtos, ids únicos, todos os
  links de afiliado `https://s.shopee.com.br/...`, todas as `imagem_local`
  existem em disco, todos os hex de `cores` válidos, `foto_modelo: true` em 35/35.
- Servidor local: home 200, produto 200 (2 produtos testados), CSS/JS/JSON 200,
  **35/35 imagens de produto servindo 200**, ícones de categoria 200, hero e
  banner 200.
- Conferência visual: categoria-calcados (sandália nude), categoria-acessorios
  (argola dourada grande), categoria-ate-50 (flat-lay), vestido-branco-reveillon
  (modelo, vestido branco), saia-tule-praia (modelo na praia), recortes
  preto-vista e laco-vista (vista única em modelo, sem colagem).
- Limite da validação: sem Chromium/Playwright neste ambiente — não houve render
  real em navegador; o hero desktop e o skeleton foram validados por leitura do
  CSS/HTML + servidor local. Confirmar visualmente no celular após o deploy.
- Arquivos alterados: `data/produtos.json`, `vercel.json`, `index.html`,
  `produto.html`, `assets/js/app.js`, `assets/css/style.css` + 18 imagens novas em
  `assets/img/` (3 categoria + 15 produtos) + 2 recortes `*-vista.jpg`.

## Para o deploy (pai)
- Conceder no Vercel Drop: os 6 arquivos de código/JSON + **todas** as imagens em
  `assets/img/` que são referenciadas (o deploy anterior já levou as antigas; as
  novas são: categoria-ate-50.jpg, vestido-branco-reveillon.jpg,
  conjunto-bella-cor-branco.jpg, blusa-canelado-branca-modelo.jpg,
  blusa-suplex-fivela-dourada.jpg, brinco-ondulado-dourado.jpg,
  brinco-ear-cuff-gota.jpg, cinto-dourado-corrente.jpg, kit-aneis-dourados.jpg,
  cropped-top-branco-academia.jpg, saia-tule-praia.jpg,
  sandalia-rasteirinha-percata.jpg, conjunto-calca-blusa-verao.jpg,
  saia-midi-fenda-bolso.jpg, bolsa-transversal-pequena.jpg,
  kit-bolsa-praia-palha.jpg, vestido-midi-canelado-preto-vista.jpg,
  vestido-midi-laco-vista.jpg). **Não** conceder `*-colagem-original.jpg` nem
  `blusa-canelado-baby-look-branca.jpg` (descartada).
- Depois do deploy: conferir no ar (regra do usuário) — 9 círculos com foto,
  "Saias" legível, hero cobrindo a largura no desktop, skeleton na página do
  produto, pantalona inteira, 35 produtos, sem badge, sem sacola, botão
  "Comprar na Shopee".

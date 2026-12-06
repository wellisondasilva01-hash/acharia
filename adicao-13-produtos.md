# Adição dos 13 produtos + correções da verificação ao vivo + revisão das 4 IAs

**Data:** 2026-12-06 (madrugada)
**Loja:** Acharia — https://vynel-shop.vercel.app/
**Status:** arquivos locais editados e validados. **NÃO houve deploy** — o `git push` fica com o agente pai.
**Catálogo:** 35 → **48 produtos**.

Fonte dos 13: `novos-30-produtos-2026-12-06.md` (aprovados e verificados no Portal do Afiliado). Preço, comissão, avaliação, vendas e link de afiliado conferidos um a um contra o md — todos batem. Nenhum dos 13 repete produto do catálogo (conferido por nome e por link).

---

## Parte 1 — Os 13 produtos novos (itens 36–48)

Todas as fotos foram **geradas** a partir da descrição (a Shopee bloqueia download direto, 404). Roupa sempre em modelo; acessório em uso/na modelo. Rodapé da loja já informa que algumas fotos são geradas.

| # | Produto | Categoria | Preço | Comissão | Aval. | Vendas | Link afiliado |
|---|---------|-----------|-------|----------|-------|--------|---------------|
| 36 | Sandália Rasteirinha Básica Sofisticada Verniz — LIZYANE CALÇADOS | Calçados | R$ 34,90 | 11,5% | 4,8 | 1 mil+ | https://s.shopee.com.br/AKchqmOFDp |
| 37 | Sandália Rasteirinha de Strass com Brilho | Calçados | R$ 34,90 | 17,5% | 4,9 | 3 mil+ | https://s.shopee.com.br/AKchrFcrNb |
| 38 | Saída de Praia Renda Curta Arrastão | Saias | R$ 19,99 | 33,5% | 4,8 | 759 | https://s.shopee.com.br/6q2pgTh00J |
| 39 | Brincos de Luxo Dourado Feminino Elegantes | Acessórios | R$ 24,32 | 13,5% | 4,9 | 4 mil+ | https://s.shopee.com.br/3VmNiONkQX |
| 40 | Kit Trio Brinco de Argola Click Lisa Ouro 18K | Acessórios | R$ 55,58 | 24,5% | 4,9 | 9 mil+ | https://s.shopee.com.br/4B24W7UcNZ |
| 41 | Conjunto Semi Joias Folheadas a Ouro 18k — Kit Trio Brincos Dourado Argola Coração — RGA Semijoias | Acessórios | R$ 24,72 | 16,5% | 4,9 | 500 | https://s.shopee.com.br/1qe9jrcpWR |
| 42 | Bolsa Feminina Meia Lua Pequena Alça Transversal | Bolsas | R$ 39,90 | 31,5% | 4,9 | 5 mil+ | https://s.shopee.com.br/70MFtAAjwq |
| 43 | Bolsa Pequena Baguete Meia Lua Alça de Ombro e Transversal — Ardari | Bolsas | R$ 39,90 | 31,5% | 4,7 | 1 mil+ | https://s.shopee.com.br/8fUTsHtuYE |
| 44 | Vestido Curto Rodado Camponesa Alcinha Estampado com Bojo e Forro — Yudis Modas | Vestidos | R$ 57,72 | 57,5% | 4,9 | 3 mil+ | https://s.shopee.com.br/9V3arUhDet |
| 45 | Vestido Midi Metalizado Moda Verão | Vestidos | R$ 38,44 | 36,5% | 4,8 | 116 | https://s.shopee.com.br/6VPzI0VUOs |
| 46 | Glamaura Vestido Curto Manga Curta Estampa Floral | Vestidos | R$ 46,24 | 36,5% | 4,7 | 149 | https://s.shopee.com.br/8KrdTPJe8L |
| 47 | Blusa Feminina Premium Manga Curta Básica Casual Chic | Blusas | R$ 33,90 | 15,5% | 4,7 | 836 | https://s.shopee.com.br/7Kz6Hd8m9y |
| 48 | Conjunto Fitness Calça Legging Flare Bailarina e Blusinha SlimFit Baby Tee — Lamovie Oficial | Conjuntos | R$ 58,45 | 41,5% | 4,8 | 441 | https://s.shopee.com.br/2BH08BrdDF |

**Atenção:** itens 45 (116 vendas) e 46 (149 vendas) têm poucas vendas — não destacar como best-seller.
**Acima de R$ 50:** 3 dos 13 (itens 40, 44, 48), todos com comissão > 15% e boas vendas — dentro do limite de 30%.

### Cores por produto (só cores verificadas no Portal — regra do usuário)

- **36 Sandália verniz (5):** Preto, Nude, Ouro, Prata, Branco. `cor_inicial: Preto`.
- **37 Sandália strass (8):** Preto, Prata, Dourado, Branco, Rose, Azul, Nude, Cafe. `cor_inicial: Preto`.
- **38 Saída de praia (11):** Rosa Claro, Preto, Branco, Off White, Bege, Verde Militar, Azul Claro, Azul Royal, Rosa Escuro, Amarelo, Vermelho. `cor_inicial: Rosa Claro`.
- **39 Brincos luxo:** sem cores (variações de estilo, sem lista clara de cores no Portal).
- **40 Kit argolas:** sem cores (variação é tamanho P/M/G, não cor).
- **41 Conjunto semi joias:** sem cores (dourado único).
- **42 Bolsa meia lua (4):** Preto, Caramelo, Cafe, Branco. `cor_inicial: Preto`.
- **43 Bolsa baguete (4):** Preto, Caramelo, Cafe, Branco. `cor_inicial: Preto`.
- **44 Vestido camponesa (6):** NUDE, Pink, Verde Claro, Marrom Claro, Preto, Vermelho. `cor_inicial: NUDE`. **"Azul Claro (esgotada)" excluída** como ordenado.
- **45 Vestido metalizado (7):** Verde, Vermelho, Azul, Prata, Ouro, Rosa, Preto. `cor_inicial: Verde`.
- **46 Vestido Glamaura (6):** Preto, Branco, Azul, Rosa, Verde, Amarelo (variações de estampa). `cor_inicial: Preto`.
- **47 Blusa premium (9):** Preto, Branco, Azul Claro, Rosa Bebê, Amarelo Claro, Marrom, Lilás, Nude, Verde Militar. `cor_inicial: Preto`.
- **48 Conjunto fitness:** sem cores (preto único).

### Fotos de variantes geradas

- **14 fotos principais** (13 novos + regeneração do conjunto-bella, ver Parte 2b), 900×1200 JPEG.
- **51 fotos de variantes de cor** geradas (mesmo produto/modelo/pose, só a cor muda), cada uma conferida visualmente antes de salvar: item 36: 4 · 37: 7 · 38: 10 · 42: 3 · 43: 3 · 44: 5 · 45: 6 · 46: 5 · 47: 8.
- **Variantes pendentes: 0.** Todas as 119 cores do catálogo têm `cores[].imagem` preenchido.
- As duas bolsas (42 e 43) foram conferidas visualmente e são claramente diferentes (42: meia-lua pequena transversal, foto noturna; 43: baguete alongada no ombro, foto diurna). A foto da saída de praia (38) também foi conferida (renda rosa clara na modelo, na praia).

---

## Parte 2 — Correções dos erros da verificação ao vivo (03:15)

### (a) Cor ativa inicial errada — CAUSA REAL ENCONTRADA E CORRIGIDA
`coresHTML` em `app.js` escolhia a cor inicial procurando a cor cuja `imagem` fosse igual à foto principal — mas nenhuma variante tinha `imagem` igual à foto principal (as variantes eram cópias byte-idênticas com nome `-cor-*.jpg`), então o `findIndex` voltava -1 e caía no índice 0 (primeira cor da lista). Foi assim que a saia-midi abria marcada "Branco" com foto preta e a blusa-canelado abria "Preto" com foto branca.
- **Correção em 3 camadas:** (1) criado o campo **`cor_inicial`** no `produtos.json` para **todos os 21 produtos com 2+ cores** — a cor da foto principal; (2) nas 12 cores de foto principal, `cores[].imagem` agora aponta para a própria `imagem_local` (e os 12 arquivos `-cor-*.jpg` duplicados foram **apagados**); (3) `coresHTML` agora prioriza **1º `cor_inicial`, 2º correspondência de imagem, 3º NENHUMA cor marcada** ("Escolha uma cor") — nunca mais a primeira da lista por acidente. Regra registrada em `_documentacao_cores`.
- **Exceção documentada:** saia-tule-praia — a foto principal é bicolor (tule preto + branco), nenhuma variante casa; `cor_inicial: Preto` (primeira cor listada; cós preto).
- **Teste:** simulação da lógica com os dados reais — saia-midi-fenda-bolso abre em **Preto** ✓, blusa-canelado-baby-look-branca abre em **Branco** ✓. Todos os produtos com 2+ cores têm `cor_inicial` válido e com `imagem === imagem_local` ✓.

### (b) Conjunto Bella com "Foto em breve" — CAUSA ENCONTRADA E CORRIGIDA
O arquivo `assets/img/conjunto-bella-cor-branco.jpg` tinha sido apagado antes do commit 46d5d37 por engano (parecia variante de cor sem uso) — mas ele era a **foto principal** do produto (`imagem_local`). Foto **regenerada** (conjunto branco em modelo) e o rewrite no `vercel.json` confirmado. Também foram preenchidos os `cores[].imagem` que faltavam em 2 produtos de cor única (conjunto-bella e cropped-top-branco-academia) apontando para a própria foto principal.

### (c) Espaço branco abaixo do botão nos cards sem bolinhas — CORRIGIDO
`.card-compact .card-body` agora é `flex: 1` (era `flex: none`) e o botão tem `margin-top: auto` — o espaço livre vai para **cima** do botão, nunca abaixo dele nem entre título e preço. Também ajustado o `.card-price` base (`margin-top: 0`) e o `.card .btn` base (`margin-top: auto`).

### (d) Nomes de cores truncados ("Verde Milita", "Mar") — CORRIGIDO
`.cores-mini-nomes { display: none }` **global** (antes só em `.card-compact`). Nos cards aparecem só as bolinhas; o nome da cor continua no `aria-label` e na página do produto, onde há espaço.

### (e) "Ver tudo →" abria visão separada — CORRIGIDO
Flag `verTudoAtivo` em `index.html`: quando o filtro vem do "Ver tudo", as seções da home **continuam visíveis** e só a grade "Todos os produtos" é filtrada, com rolagem suave até ela. Troca manual de filtro limpa a flag e volta ao comportamento de catálogo. Deep links (`?categoria=`, `?ocasiao=`, busca) não mudaram. Depois da revisão do ChatGPT, o binding foi reorganizado na função nomeada **`ligarVerTudo()`** (o comportamento já estava correto).

### (f) Card cortado na borda direita dos carrosséis — CORRIGIDO
`.carousel` e `.vitrine-linha` ganharam respiro no fim do scroll (ver reconciliação DeepSeek abaixo: agora via `::after` + `scroll-padding-right`).

---

## Correções das 4 IAs (aplicadas junto, sem conflito)

### ChatGPT — lógica app.js + produtos.json
- `cor_inicial` + prioridade em `coresHTML` (ver 2a) e `ligarVerTudo()` (ver 2e).
- `carregarCatalogo` com promise em andamento (sem fetches simultâneos) + retry (2 tentativas por URL, 400 ms).
- Helper **`precoNum(p)`** (número finito ou `null`) usado em filtros, ordenação, `cardHTML`, `renderLooks`, página de produto e JSON-LD — nada de `NaN` em preço.
- **`estrelas()`** com guarda contra NaN (nunca "NaN de 5").
- `renderGrid` filtra produtos sem id/nome/link; `cardHTML` só renderiza CTA com link válido (sem `href="null"`) e preço só se válido.
- `aplicarFiltros` valida categoria/ocasião contra valores conhecidos e ignora `precoMax` NaN.
- `renderLooks` ignora looks sem peças válidas (nada de `pecas[0] undefined`) e soma preços com `precoNum`.
- Handler global de erro de imagem: se a **variante de cor** falhar, volta para a foto original do produto (`data-srcOriginal` / `data-cor-fallback`) em vez do placeholder. `ligarCoresProduto` guarda a foto original antes de trocar.
- Favoritos continuam persistidos (localStorage, sem mudança).

### Gemini — HTML + acessibilidade (index.html e produto.html)
- **CRÍTICO:** o `<script type="application/ld+json">` dentro de `innerHTML` nunca executava (e podia romper o parser) — agora o JSON-LD é criado via `document.createElement('script')` + `JSON.stringify` (produto.html).
- Hierarquia: o título "Categorias" virou `<p class="titulo-secao">` (estilizado igual ao h2) para o h1 do hero ser o primeiro título da página.
- Breadcrumb: `<p>` → `<nav aria-label="Breadcrumb"><ol>` com `aria-current="page"` no produto.
- **Skip-link** "Pular para o conteúdo principal" (index.html → `#conteudo` no `<main>`; produto.html → `#conteudo`).
- `aria-live="polite"` no contador de resultados (`#contador`) e no "Carregando o achadinho…".
- `aria-hidden="true"` nos ícones (☰ ⌕ ‹ › ✕ ⌂ ♥) com `aria-label` nos botões; `type="button"` no menu-btn e no botão de busca do header.
- Carrosséis com `tabindex="0"` + `role="region"` + `aria-label`; pílulas de Destaques com `aria-pressed` atualizado ao trocar.
- **Foco preso no modal #painel** (`abrirPainel`): foca o botão fechar ao abrir, Tab circula só dentro do painel, Escape fecha (Escape já era tratado globalmente) e o foco volta para onde estava.
- SEO: `og:image` e `canonical` com **URL absoluta** (index.html fixos; produto.html dinâmicos por produto, com `og:image` da foto do produto).
- `width`/`height` nas `<img>` do hero (1600×1067, conferido) e do banner (corrigido para **900×300**, o tamanho real do arquivo — o valor anterior 2736×912 estava errado).
- Alvos de toque: menu-btn, icon-btn e car-btn já tinham 44×44px; `.ver-tudo` já tinha `min-height: 44px` — nada a mudar.

### DeepSeek — CSS mobile (style.css)
- Barra inferior: `padding-bottom` 72px → **88px** + safe-area; `scroll-padding-bottom` igual no `html`; sticky-cta `z-index` 60 → **70** e padding da página com CTA 141px → **145px**.
- Card cortado à direita: respiro via **`::after { flex: 0 0 8px }` + `scroll-padding-right: 16px`** em `.carousel` e `.vitrine-linha`, e cards com `flex: 0 0 clamp(140px, 44%, 200px)`.
- 360px: logo 28px → **24px**; selects/inputs da toolbar com `width: 100%`; hero com `aspect-ratio: 4/5` em vez de 380px fixo (com `aspect-ratio: auto` e 420px a partir de 768px); `.cat-nome` 12px com no máximo 2 linhas.
- Contraste do rodapé: `.copy` e `.disclaimer` de rgba .5/.65 para **.75** (≥ 4.5:1 sobre o navy).
- CSS do skip-link adicionado.

### Grok — revisão crítica (app.js + produto.html)
- `renderLooks` protegido contra look sem peças (ver ChatGPT).
- Validação de preço/link/id/nome em todo card + helper `precoNum` (ver ChatGPT).
- **Microcopy "Avaliação real…" NÃO aparece quando o produto não tem avaliação** — antes caía num texto genérico mesmo sem nota. Agora: só renderiza quando há avaliação **e** vendas; sem nota, não renderiza nada.
- JSON-LD via `JSON.stringify` + `createElement` (ver Gemini).
- `estrelas()` com guarda NaN (ver ChatGPT).
- Troca de cor com fallback para a foto original (ver ChatGPT).

### Reconciliações (decisões registradas — não reabrir sem motivo)
1. **Vão branco nos cards (DeepSeek vs correção já aplicada):** DeepSeek sugeriu `.card-body { flex: none }` + remover `margin-top: auto` do preço + `align-items: flex-start`. **Mantida a correção já aplicada** (`flex: 1` + botão `margin-top: auto`): cards de altura igual, botão fixo embaixo, e o objetivo do DeepSeek (nada de vão abaixo do botão) está cumprido. NÃO aplicar `flex: none` / `align-items: flex-start`.
2. **Nomes de cores (DeepSeek vs correção já aplicada):** DeepSeek sugeriu esconder os nomes só no mobile e mostrar a partir de 768px. **Mantido o esconder global** — os cards de desktop (280px) também truncavam os nomes, então só bolinhas em todo lugar é o certo.
3. **Respiro do scroll (DeepSeek vs padding-right já aplicado):** o `::after` do DeepSeek é a correção robusta e **substitui** o `padding-right: 20px` que estava aplicado — troquei um pelo outro (sem somar os dois, para não dobrar o espaçamento).

---

## vercel.json — reconciliação dos rewrites

- **158 rewrites** (153 imagens + 5 não-imagem: `/admin`, `/data/produtos.json`, `/assets/js/app.js`, `/assets/css/style.css`, `/assets/video/hero-banner.mp4`). 0 fontes duplicadas.
- **65 rewrites novos** adicionados (14 fotos principais + 51 variantes).
- **19 rewrites mortos removidos:** 12 das variantes duplicadas apagadas na correção 2a + 7 órfãos sem referência em lugar nenhum do repo (versões antigas de arquivos que hoje usam `-modelo.jpg`/`-vista.jpg`: blusa-regata-cut-out-marrom, calca-legging-canelada-vinho, short-fitness-canelado-marrom, short-saia-academia-branco, top-cropped-frente-unica-branco, vestido-midi-canelado-preto, vestido-midi-laco). Os 7 arquivos órfãos continuam no disco (não apagados), só sem rewrite.
- Conferido: todo `imagem_local` + `cores[].imagem` do JSON e toda imagem estática (hero, banner, círculos de categoria) tem rewrite.

---

## Validação (tudo antes de terminar)

- `node --check` em `assets/js/app.js` ✓ e nos scripts inline de `index.html` e `produto.html` ✓.
- JSON válido (`data/produtos.json`, `vercel.json`) ✓.
- Servidor local: home `/`, `/index.html`, `/produto.html?id=...`, CSS, JS e JSON — todos **200** ✓.
- **Todas as 153 imagens referenciadas retornam 200** no servidor local (nenhuma 404) ✓.
- **48 produtos**, todos com imagem, preço e link de afiliado; **0 ids duplicados, 0 links duplicados** ✓.
- **119 cores no catálogo, 119 com `cores[].imagem`** ✓. Todos os produtos com 2+ cores têm `cor_inicial` válido com `imagem === imagem_local` ✓.
- "Foto em breve" só existe dentro da função `placeholderHTML` (produto sem foto) — **0 produtos com foto mostram o placeholder** ✓.
- Os 13 novos conferidos contra o md: preço, comissão, link e cores — **todos OK** ✓.

## Arquivos alterados (git status)

- Modificados: `assets/css/style.css`, `assets/js/app.js`, `data/produtos.json`, `index.html`, `produto.html`, `vercel.json`.
- Apagados: 12 arquivos `-cor-*.jpg` duplicados (variantes byte-idênticas à foto principal).
- Novos: 65 imagens (14 principais + 51 variantes) + `conjunto-bella-cor-branco.jpg` regenerado.
- **Não tocado:** `novos-produtos-madrugada-2026-12-06.md` (arquivo do cron das 03:30, não é deste trabalho).

## Pendências (fora deste trabalho)

- **5 produtos ainda sem avaliação** (`avaliacao: null` — precisa verificar no Portal, nunca inventar): Vestido Midi Canelado Preto (fenda), Vestido Canelado Rosa Pink, Vestido Curto Camponesa Vermelho, Vestido Curto Estampado Floral, Vestido Midi Suplex Preto Floral.
- **Faltam 17 produtos da busca dos 30** (o Portal expirou no meio; o login precisa ser refeito pelo usuário).
- **Deploy pendente:** `git push origin master:main` + verificação ao vivo do site (fica com o agente pai).

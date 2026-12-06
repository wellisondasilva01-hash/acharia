# Correção dos cards compactos + "Ver tudo" + copy persuasiva

Data: 2026-12-06 (madrugada). **Sem deploy** — só arquivos locais em `~/workspace/vynel-shop-v2/`.
Arquivos alterados: `assets/css/style.css`, `assets/js/app.js`, `index.html`, `produto.html`,
`data/produtos.json` (só o banner do hero).

## 1. Cards compactos de verdade (os 7 problemas do celular)

1. **Destaques enormes** — causa: `.carousel .card { flex: 0 0 78% }` (quase 2/3 da tela).
   Agora: `flex: 0 0 44%; max-width: 200px` no mobile → ~2 cards por tela na linha
   (foto ~176px de altura, abaixo do teto de 200px). Vitrines (`Mais para você`,
   `Achadinhos`, `Novidades`) com a mesma base de 44% (antes: 168px fixos).
   Tablet/desktop preservados com `max-width` próprio (carrossel 300/320px;
   linhas 220/240px) — sem o `max-width: 200px` da base eles ficariam travados.
2. **Espaço branco vazio no meio do card** — causa: `.card-price { margin-top: auto }`
   + `.card-body { flex: 1 }` empurravam preço/botão para o fim do card esticado.
   Agora: corpo compacto com `flex: none`, preço com `margin-top: 0`, gaps fixos de
   6px. O conteúdo flui colado (foto → título → avaliação → preço → botão); o
   eventual respiro fica ABAIXO do botão, nunca entre título e preço.
3. **Botão quebrava em 2 linhas** — agora `white-space: nowrap`, 12px, padding
   lateral 6px, altura 36px. Texto "Comprar na Shopee" cabe numa linha no card
   estreito (~141px). Os cards relacionados da `produto.html` também passaram a
   usar `{ compact: true }`, porque o botão normal (14px) estouraria neles.
4. **"Todos os produtos" com 1 card gigante por linha** — grade endurecida:
   `repeat(2, minmax(0, 1fr))`, `gap: 8px`, `.card` e `.card-body` com
   `min-width: 0` (o conteúdo não pode mais alargar a coluna). Tablet 3 colunas
   e desktop 4 colunas também com `minmax(0, …)`.
5. **Títulos/cores truncados** — título com `line-clamp: 2` (com e sem prefixo) +
   `min-height` de 2 linhas (altura uniforme); cores nos cards compactos mostram
   SÓ as bolinhas (`.cores-mini-nomes { display: none }` — os nomes seguem no
   `aria-label` para acessibilidade).
6. **Barra inferior cobria conteúdo** — `body.has-bottom-nav` com
   `padding-bottom: calc(72px + safe-area)`; com CTA fixo na página de produto,
   `calc(141px + safe-area)`; CTA fica a `calc(57px + safe-area)` do fundo;
   `scroll-padding-bottom` no `html` e `scroll-margin-top: 130px` no catálogo
   (para o "Ver tudo" não esconder o título atrás do header fixo).
7. **Ordenação de beleza também no Destaques** — o problema real: os 35 produtos
   têm `foto_modelo: true`, então o desempate caía na avaliação e o cinto
   (★ 5,0) e a bolsa iam para o topo. Novo critério em `ordenarVitrine`:
   foto em modelo → **roupa antes de acessório** (vestidos/blusas/calças/
   conjuntos/saias) → avaliação → vendas. Aplicado nos 3 modos de Destaques
   (novidades = 8 mais recentes; vendidos = top 12 por vendas; tendências =
   filtro de ocasião), sempre com os pares "mais caro à direita".

## 2. Botão "Ver tudo →" nas linhas

- Ao lado do título de **Destaques, Mais para você, Achadinhos até R$ 50 e
  Novidades** (classe `.ver-tudo`, 44px de toque, dourado). O "Ver tudo" antigo
  da fileira de pílulas do Destaques foi removido (duplicado).
- Ao clicar: filtra a grade "Todos os produtos" com a mesma seleção da linha e
  rola até ela (`scrollIntoView`, com `scroll-margin-top`):
  - Destaques → os 8 da pílula ativa no momento;
  - Mais para você → todos, na ordem da vitrine;
  - Achadinhos → categoria "Achadinhos até R$ 50" (preço ≤ R$ 50);
  - Novidades → os 8 mais recentes.
- Implementação: `aplicarFiltros` ganhou o parâmetro `colecao` (array de ids);
  o estado fica em `colecaoAtual/colecaoChave/colecaoNome`; o título da grade
  muda ("Destaques", "Novidades", "Achadinhos até R$ 50"); a URL ganha
  `?colecao=destaques|novidades` (e `?colecao=ate-50` abre a categoria);
  mudar qualquer filtro manual limpa a coleção; trocar a ordenação mantém.
- Reaproveita `aplicarFiltros`/`aplicar()` — nenhuma página nova.

## 3. Textos persuasivos (copy) — antes → depois

Regras seguidas: frases curtas; sem desconto/urgência falsa, sem depoimento e
sem dado inventado; nada de preço/avaliação/link alterado. O aviso de afiliado
(legal) foi mantido intacto no rodapé, no painel Perfil e na página do produto.

| Onde | Antes | Depois |
|---|---|---|
| Faixa do topo | Compra finalizada na Shopee — pagamento seguro por lá | Achadinhos verificados · Compra segura na Shopee |
| Hero — eyebrow | Achadinhos escolhidos a dedo | Escolhidos a dedo, só para você |
| Hero — título | Bonito, bom e com preço justo. A gente já garimpou para você. (11 palavras) | **O look que você merece, sem pagar caro.** (8 palavras) |
| Hero — subtítulo | Vestidos, blusas, calçados e acessórios femininos na Shopee — só entra aqui o que tem avaliação real, muitas vendas e aquele preço que cabe no dia a dia. | Peças com avaliação real de quem comprou. A gente garimpou — você só escolhe. |
| Hero — microcopy | Compra segura na Shopee · Avaliação real de quem comprou | ★ Avaliação real de quem comprou · Compra segura na Shopee |
| Banner Réveillon | Tendência · Réveillon 31 de dezembro / Réveillon: looks brancos até R$ 50 | Réveillon · 31 de dezembro / **Looks brancos até R$ 50 para brilhar na virada** |
| Faixa de confiança | Compra segura na Shopee / o pagamento acontece por lá | Compra segura / pagamento direto na Shopee |
| Faixa de confiança | Avaliação real de quem comprou / nota e vendas da Shopee | Avaliação real de quem comprou / nota de quem já comprou |
| Faixa de confiança | Preço conferido na Shopee / sem desconto inventado | Preço justo, conferido / sem desconto inventado |
| Faixa de confiança | Escolhido a dedo, não é catálogo / só entra o que vale o clique | Escolhido a dedo / não é catálogo — só o que vale a pena |
| Destaques (sub) | Escolhidos a dedo, não é catálogo. Arraste para o lado e descubra. | A seleção da semana. Arraste e descubra. |
| Mais para você (sub) | Recomendados para você | Escolhidos para o seu estilo. |
| Achadinhos (sub) | Preço pequeno, look grande. Tudo conferido na Shopee. | Preço pequeno, look de milhões — tudo conferido. |
| Looks (sub) | As peças combinando — é só escolher as que você quer. | Tudo combinando. É só escolher e arrasar. |
| Por ocasião (sub) | Você pensa no momento, a gente já separou o look. | Para cada momento, um look pronto. |
| Novidades (eyebrow) | Chegaram agora | Acabaram de chegar |
| Como funciona 1 | Você escolhe o achadinho aqui / A gente já filtrou: avaliação real, muitas vendas e preço justo. | **Escolha sem erro** / Só entra aqui o que tem avaliação real e preço justo. |
| Como funciona 2 | Clica e vai para a Shopee / O botão leva direto para a página do produto na Shopee. | **Um clique e é seu** / Você vai direto para o produto na Shopee. |
| Como funciona 3 | Compra por lá, com segurança / Pagamento e entrega são da Shopee. A gente pode receber uma comissão, sem custo extra para você. | **Compre tranquila** / Pagamento e entrega pela Shopee, com total segurança. |
| Rodapé (sobre) | Curadoria de achadinhos femininos na Shopee. Peças escolhidas a dedo, com preço e avaliação verificados. | Achadinhos femininos escolhidos a dedo na Shopee — para você se sentir linda sem pagar caro. |
| Rodapé (como funciona) | Você escolhe o produto aqui / Clica em "Comprar na Shopee" / A compra acontece na Shopee, com segurança | Escolha o seu favorito / Clique em "Comprar na Shopee" / Compre com segurança por lá |
| Produto — "Combina com" | Combina com | Combina com você |
| Produto — relacionados | Você também pode gostar | Você também vai amar |
| Produto — não encontrado | Produto não encontrado ou indisponível. | Ops! Esse achadinho não foi encontrado. |
| Grid vazio | Nenhum produto encontrado com esses filtros. Tente outra busca. | Nenhum achadinho com esses filtros. Tente outra busca. |
| Favoritos vazio | Você ainda não favoritou nada. Toque no coração de um produto para guardá-lo aqui. | Você ainda não favoritou nada. Toque no ♥ de um achadinho para guardá-lo aqui. |
| Perfil (sobre / passos) | Texto longo original (ver `mostrarPerfil` no git) | "…para você se sentir linda sem pagar caro…" + passos "Escolha sem erro / Um clique e é seu / Compre tranquila" |

O banner do hero em `data/produtos.json` foi atualizado com o mesmo título e
subtítulo novos (o JS sobrescreve o HTML estático a partir do JSON — os dois
precisam estar iguais; `cta` do JSON ajustado para "Ver coleção").
**Não mexido:** layout do hero, layout do banner Réveillon, cores navy/cream/
gold, texto do botão "Comprar na Shopee", sacola (removida), os 5 produtos sem
avaliação (aguardam Portal).

## 4. Validação (tudo passou)

- `node --check` em `assets/js/app.js` e nos scripts inline de `index.html` e
  `produto.html`: OK. `produtos.json` e `vercel.json`: JSON válido.
- Teste de lógica Node (`/tmp/teste-vitrine.js`, com stubs de DOM): **20/20 PASS** —
  35 produtos com imagem/preço/link de afiliado; 0 violações da regra
  "mais caro à direita" nos pares; 0 violações da beleza não-crescente entre
  pares; 3 primeiros da vitrine são roupa em modelo (short saia branco,
  top cropped branco, blusa suplex dourada); 1º card de Destaques nos 3 modos
  e de Novidades é roupa em modelo; `ordenarVitrine` idempotente; coleção
  Destaques filtra exatamente os 8 ids; `ate-50` só traz preço ≤ 50; os 5
  sem avaliação renderizam sem ★; nenhum card usa placeholder.
- Servidor local: home 200, produto 200, CSS/JS/JSON 200, **60/60 imagens
  locais 200** (zero 404) e todas com rewrite no `vercel.json`.
  Detalhe: as 15 URLs remotas da Shopee no campo `imagem` dão 200 com
  User-Agent de navegador (o curl sem UA leva 404 do Shopee) — e de todo modo
  nunca são carregadas, porque os 35 produtos têm `imagem_local`.
- Sanidade por grep: zero ocorrências de "Quero esse achadinho", "sacola" e
  "pills-ver-tudo" no código.
- Erros encontrados e corrigidos durante a revisão: (a) o `max-width: 200px`
  da base travava os cards de tablet/desktop (220/240px) — `max-width` agora
  é definido por breakpoint; (b) o `white-space: nowrap` no botão genérico
  `.card .btn` estouraria os cards relacionados da `produto.html` (14px) —
  esses grids passaram a usar `{ compact: true }`.

## 5. ATENÇÃO — edição concorrente no mesmo arquivo

Enquanto este trabalho rodava, outro agente editou `assets/js/app.js` em
paralelo (commit `5808790` "Hero refeito…" já estava no HEAD quando comecei, e
a função `coresHTML` foi alterada depois: o bloco de cores só aparece com 2+
cores e a cor ativa inicial passa a ser a da foto principal). Também surgiram
arquivos não rastreados `assets/img/*-cor-*.jpg` (imagens por variação de cor)
que **não são referenciados** por `data/produtos.json` e não têm rewrite no
`vercel.json`. Minhas mudanças não conflitam com as dele (funções diferentes)
e toda a validação acima rodou com a árvore combinada — mas **é preciso
reconciliar antes do deploy**: confirmar se a mudança em `coresHTML` fica, e
decidir se as imagens `*-cor-*.jpg` entram no catálogo (com `cores[].imagem`
+ rewrites) ou ficam de fora. Não commitei nada localmente por causa disso.

## 6. O que conferir no celular depois do deploy

- Destaques: ~2 cards compactos por tela na horizontal, foto ~176px, botão
  "Comprar na Shopee" numa linha só, 36px.
- Linhas (Mais para você / Achadinhos / Novidades): sem espaço branco entre
  título e preço; cores só com bolinhas, sem nomes cortados; títulos em até
  2 linhas.
- "Todos os produtos": grade de 2 colunas no mobile, cards compactos.
- 1º card do Destaques e do "Todos": roupa em modelo (ex.: short saia branco,
  top cropped branco) — nunca bolsa/cinto no topo.
- "Ver tudo →" ao lado de cada título: abre a grade já filtrada (Destaques =
  8 da pílula ativa; Novidades = 8 mais recentes; Achadinhos = só ≤ R$ 50;
  Mais para você = todos) e rola até ela; o título da grade muda junto.
- Rolar até o fim da página: nada escondido atrás da barra inferior
  (Home/Buscar/Favoritos/Perfil); na página do produto, o CTA fixo fica
  acima da barra.
- Textos novos do item 3 (hero curto, "look de milhões", "Compre tranquila").

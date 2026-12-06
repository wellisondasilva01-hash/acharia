# Novo topo da Acharia — proposta do ChatGPT, mais horizontal

Data: 2026-12-06. Base: mockup do ChatGPT aprovado pelo dono ("quero o do ChatGPT, mas quero ela mais horizontal"). **Nada foi deployado** — pronto para revisão do ChatGPT e do Gemini e deploy pelo agente pai.

## O que mudou

### 1. Hero único, dividido e horizontal (`index.html` + `assets/css/style.css`)
- Antes: foto da modelo em cima (4/5, ~457px) + bloco navy com texto abaixo (~200px) — hero total de ~660px no celular, antes ainda do banner Réveillon e da faixa de confiança.
- Agora: **um só bloco, duas colunas em todas as telas — modelo à esquerda (47%), texto à direita em fundo creme `#FAF7F2` (53%)**, sem nada por cima da modelo, sem subtítulo, sem carrossel.
- Texto compacto, só 3 elementos: chapéu "ESCOLHIDOS A DEDO, SÓ PARA VOCÊ", frase "O look que você merece, sem pagar caro." e botão "Ver coleção →" (link `?categoria=ate-50`, como antes).
- **Medidas finais do hero:**
  - Celular: **280px de altura (máx. 300px)**, ~33% da tela de 844px.
  - Tablet (≥768px): **380px** (máx. 420px), colunas 45% / 55%.
  - Desktop (≥1024px): **420px** (máx. 420px), largura máx. 1440px centralizada.
- Fotos: as mesmas de antes — `hero-poster-mobile.jpg` (800×1200) no celular e `hero-poster.jpg` (1600×1067) no desktop, `object-fit: cover`, sem distorção. Corte calculado: celular ~15px nas laterais (modelo inteira na vertical); desktop ~12px na vertical; tablet corta as laterais com a modelo centrada (aceitável — ela está no meio da foto).
- Conteúdo antes dos produtos caiu de ~930px para ~500px no celular (quase metade): hero 280 + círculos de categoria + cabeçalho de Destaques.

### 2. Banner de Réveillon removido
- Elemento `<a class="banner-tendencia">` removido do `index.html`, CSS `.banner-tendencia` removido do `style.css`, imagem `assets/img/banner-reveillon.jpg` apagada e seu rewrite removido do `vercel.json`.
- **Mantidos:** a ocasião `reveillon` nos produtos, o tile "Réveillon" em "Por ocasião" e o filtro `?ocasiao=reveillon` — só o banner saiu.

### 3. Faixa de confiança saiu do topo e foi para o rodapé
- Removidos do topo: a linha `.trust-micro` dentro do hero ("★ Avaliação real de quem comprou · Compra segura na Shopee") e a seção `.trust-strip` com os 4 itens (Compra segura / Avaliação real / Preço justo / Escolhido a dedo) — o dono tinha dito que também não gostou dessa parte.
- CSS `.banner-tendencia`, `.trust-strip` e `.hero-content .trust-micro` removidos (a regra global `.trust-micro` foi mantida: a página de produto `produto.html` ainda usa a classe para a linha "Compra segura na Shopee" perto do botão de comprar).
- Nova linha no rodapé, antes do aviso de afiliado: `<p class="footer-trust">★ Avaliação real de quem comprou · Compra segura na Shopee</p>` (dourado claro sobre navy, 13px).

### 4. Hero/frases/banners só na home
- Em `aplicar()` (`index.html`), quando a página está filtrada (busca, `?categoria=`, `?ocasiao=`, preço ou coleção — e não é "Ver tudo"), agora ficam escondidos também o **hero** e os **círculos de categoria** (`secao-categorias`), além das seções que já eram escondidas. A página filtrada vai direto a título + filtros + produtos.
- Sem filtro, o hero aparece normalmente. O "Ver tudo" continua mostrando a home inteira (comportamento anterior preservado). O CTA "Ver coleção →" filtra para `ate-50` e, por consequência, esconde o hero — comportamento esperado.
- Decisão registrada para a revisão: esconder os círculos de categoria junto com o hero foi interpretação de "ir direto a título + filtros + produtos"; o menu de categorias do cabeçalho continua disponível para trocar de categoria.

### 5. Limpeza para a revisão das IAs
- `data/produtos.json`: chave `banners` removida (o hero agora é texto fixo no HTML). `assets/js/app.js`: referências a `banners` removidas do normalizador do catálogo (3 pontos). Bloco JS que preenchia o hero a partir do banner removido do `index.html`.
- Nenhuma referência restante a `banner-tendencia`, `trust-strip`, `hero-titulo`, `hero-subtitulo`, `hero-cta` ou `banners` no código (só `hero-banner.mp4`, arquivo antigo não usado, que não foi tocado).

## O que NÃO foi alterado
Produtos, preços, links de afiliado, cores, ordenação, filtros, busca, favoritos, "Ver tudo", looks, ocasiões, cards — nada disso foi tocado.

## Validação (local, tudo OK)
- `node --check assets/js/app.js` OK; `data/produtos.json` válido; `vercel.json` válido; CSS com chaves/parênteses balanceados (288/288, 257/257).
- Servidor local: home, produto, CSS, JS e JSON = 200. **236 imagens locais referenciadas = 200, 0 erros.** As 15 URLs remotas da Shopee são as mesmas do HEAD (pré-existentes, não alteradas).
- **138 produtos intactos:** 0 ids perdidos, 0 ids novos, 0 links alterados, 0 preços alterados, 0 cores alteradas (comparado com o git HEAD).
- **Validação visual: por cálculo geométrico, não por screenshot** — não há navegador headless disponível neste ambiente (sem Chromium/Firefox). Medidas conferidas: altura do hero 280/380/420px; texto do hero ~179px de conteúdo em 280px no celular (sem vazamento); cortes de foto calculados acima. **Recomendado: o agente pai conferir o visual no navegador (nuvem) antes do deploy, e o dono conferir no celular depois.**

## Arquivos alterados (git diff vs HEAD)
- `index.html` (−50/+~20 linhas), `assets/css/style.css` (−92/+~40), `assets/js/app.js` (6 linhas), `data/produtos.json` (−10 linhas, só o `banners`), `vercel.json` (−4 linhas), `assets/img/banner-reveillon.jpg` (apagado). Total: 6 arquivos, +42/−120 linhas.

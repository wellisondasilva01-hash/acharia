# Acharia v2 — Testes executados (2026-12-06)

## Servidor local + HTTP (todos 200)

Servido com `python3 -m http.server`, conferido com curl:
- `index.html`, `produto.html?id=calca-pantalona-duna-elisjeans`, `admin.html` → 200
- `assets/css/style.css`, `assets/js/app.js`, `data/produtos.json` → 200
- `assets/img/hero-poster.jpg`, `assets/video/hero-banner.mp4` → 200
- `vercel.json`, `sitemap.xml`, `robots.txt` → 200

## Validação de dados (script Node)

- `produtos.json`: JSON válido, 20 produtos, ids únicos, todos ≤ R$ 50, todos com link `https://s.shopee.com.br/…`
- Fotos: 20/20 produtos com foto (15 originais + 5 geradas); todos os caminhos `imagem_local` existem no disco; todas as imagens são JPEG válidos
- Vídeo: `hero-banner.mp4` 6,08s, 720×1280, 1,3 MB, H.264 + faststart; poster `hero-poster.jpg` extraído do próprio vídeo
- `vercel.json`: 25 rewrites — cobrem `/data/produtos.json`, `/assets/js/app.js`, `/assets/css/style.css`, `/assets/video/hero-banner.mp4` e as 20 imagens
- Nenhum resto de "Vynel" em `index.html`, `produto.html` ou `admin.html`

## Validação de código (Node)

- `assets/js/app.js`: sintaxe OK (`node --check`)
- Scripts inline de `index.html`, `produto.html`, `admin.html`: sintaxe OK (`new Function`)
- Todos os ids referenciados pelo JS existem nas páginas (`carrossel-destaques`, `car-prev/next`, `grid-ate-50`, `lista-looks`, `grade-ocasiao`, `sticky-cta`, etc.)
- Todas as funções chamadas nos scripts inline estão definidas em `app.js`

## Regras comerciais conferidas

- Nenhum preço, desconto, avaliação, venda ou depoimento inventado; campos sem registro ficam `null` e não são exibidos
- Rejeitados documentados em `CATALOGO.md` (comissão 1,5%, preço > R$ 50, comissão 9%/7%/3%)
- CTA sem falsa urgência; microcopy de confiança só com dados reais do produto

## Limitações (não foi possível testar aqui)

1. **Renderização visual real em navegador: NÃO testada.** O Chromium local (`/opt/meta-chromium/chrome`) não inicia neste ambiente — erro `Hatch WebGL domain policy is required for browser startup` (tentado com `--headless=new` e `--headless`, com `--no-sandbox` e `--disable-dev-shm-usage`). A validação foi estrutural (HTTP, sintaxe, ids, rewrites, CSS revisado). **Conferir visualmente no celular (360/390px), tablet (768px) e desktop após o deploy na Vercel** — especialmente: hero com vídeo, carrossel de destaques, bottom nav, CTA fixo na página de produto e ausência de rolagem horizontal.
2. **Deploy não executado:** subagentes não operam o navegador ao vivo; o redeploy na Vercel precisa do agente principal (mesmo fluxo da v1: Vercel Drop com os arquivos listados no README).
3. **Verificação de 5 produtos extras no Portal:** precisa de navegador ao vivo com login do Portal do Afiliado (ver README, pendência 1).

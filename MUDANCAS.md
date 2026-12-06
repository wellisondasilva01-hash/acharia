# Acharia v2 — Relatório de mudanças (vs. Vynel Shop v1)

Data: 2026-12-06 · Pasta: `~/workspace/vynel-shop-v2/` (a v1 em `~/workspace/vynel-shop/` e no ar NÃO foi alterada)

## 1. Novo nome: Acharia

- **Escolhido: Acharia** — *"Achadinhos escolhidos a dedo, para você."*
- Por quê: inventado a partir de *achar* ("eu acharia" = eu encontraria) — evoca *achadinhos* sem usar a palavra genérica, que não dá para possuir. Curto, feminino (terminação -ia, como Maria/Sofia), soa como boutique, não como loja de desconto. Checagem na web em 2026-12-06: nenhuma loja idêntica encontrada.
- Rejeitados com motivo: **Lunara** (colisão: Lunara Moda Feminina, Uberlândia/MG), **Amora** (lotado: Amora Store Brás 500k+, Amora Fashion Goiânia, etc.), Beluna/Lumara/Luarina/Achadinhos da Bella (todos com loja ativa).
- Pendente: conferir `@acharia`, `acharia.com.br` e INPI antes do lançamento.

## 2. Design — referências famosas adaptadas (ver DESIGN.md)

Estudadas com fontes reais: **Zara** (monocromo editorial, fotografia como única cor), **COS** (uma fonte, hairlines, espaço generoso), **Everlane** (transparência como confiança, CTA retangular preto), **Glossier 2026** (rosa aposentado para um wash; feminilidade na foto e na voz, não no chrome), **Sephora** (cards idênticos + avaliação visível = escaneabilidade), **Revolve/Anthropologie** ("shop the look": vende-se o look, não a peça).

Aplicado:
- **Paleta de confiança:** azul-marinho profundo `#0F2A43` (cor de banco/PayPal — confiança com dinheiro) + creme `#FAF7F2` + dourado suave `#C9A86A` só como pontuação. Verde-escuro rejeitado como primária (leria "eco/saúde"); rosa rejeitado no chrome (o visual antigo que o usuário não gostou).
- **Tipografia:** Fraunces (serif de display, desejo) + Inter (sans limpo, clareza). Antes: fonte genérica sem personalidade.
- **Layout clean minimalista:** 0px radius, hairlines 1px, sem sombras, sem gradientes, muito espaço em branco (48–80px entre seções), cards idênticos 3:4.
- **Mobile-first de verdade:** grid 2 colunas no celular, navegação inferior fixa (Início / Achadinhos / Looks / Ocasião), header sticky, botões ≥48px, sem rolagem horizontal (`overflow-x: hidden`).

## 3. Botão de compra atraente

- Antes: "Ver na Shopee", botão pequeno e genérico.
- Agora: **"Quero esse achadinho"** — grande (52px), marinho, largura total no mobile, com microcopy de confiança logo abaixo ("🔒 Compra segura na Shopee · pagamento por lá" + avaliação real com vendas).
- Na página do produto: CTA fixo na base da tela enquanto rola (preço + botão sempre visíveis).
- Sem mentira: nada de "últimas unidades", countdown, desconto inventado ou "de R$ 99 por R$ 49". Urgência só com dado real (vendas/avaliação da Shopee).

## 4. Experiência que gera desejo

- **Hero com vídeo:** vídeo fashion de 6s, 720p, 1,3 MB, mudo, em loop, com poster e fallback em imagem. Carregamento protegido: `preload="none"`, só toca quando visível na tela, **pausado em conexão lenta** (save-data / 2G / 3G). Frase forte: *"Bonito, bom e com preço justo. A gente já garimpou para você."*
- **Faixa de confiança** (4 selos reais, sem invenção): compra segura na Shopee, avaliação real, preço conferido, escolhido a dedo.
- **Destaques da semana em ROLAGEM LATERAL** (adendo do usuário): carrossel horizontal com setas no desktop e arraste com o dedo no mobile, scroll-snap por card.
- **Achadinhos até R$ 50** (8 mais bem avaliados, selo dourado).
- **Looks completos** (novo): 3 looks com peças que combinam + total do look — vende o outfit, não a peça.
- **Por ocasião** (novo): tiles Dia a dia / Trabalho / Festa / Praia / Treino, com foto real da categoria.
- **Como funciona** (3 passos, tira o medo de golpe).
- Sem depoimentos inventados, sem avaliações falsas, sem foto de cliente falsa.

## 5. Mais produtos — 20 verificados (meta era 25)

- v1 tinha 12 produtos; v2 tem **20**, todos com preço ≤ R$ 50 e link de afiliado verificado. Fontes por produto em `CATALOGO.md`.
- **TODOS com foto (20/20):** 15 fotos originais da Shopee + 5 geradas por IA fiéis ao produto anunciado (short fitness marrom, legging canelada vinho, short saia branco, regata cut out marrom, top cropped branco). Nenhuma foto de outro produto foi usada — isso está declarado no rodapé.
- **Não chegou a 25 sem inventar:** faltam 5. Categorias zeradas (sem nenhum produto verificado): conjuntos, saias, bolsas, calçados, acessórios. As 5 bolsas candidatas (A1–A5) e novos produtos precisam de verificação no Portal do Afiliado com navegador ao vivo — ver `CATALOGO.md` ("Gaps") e `README.md` (pendências). Rejeitados documentados: vestido midi algodão e cropped com renda (comissão 1,5%), 6 vestidos acima de R$ 50, legging Froog (9%), etc.

## 6. Mantido da v1 (e melhorado)

Busca, filtros (categoria + ocasião + preço + ordenação), 9 categorias, página de produto, `/admin` com login real (hash SHA-256, sem senha no código), SEO (meta, OG, JSON-LD, sitemap, robots), aviso de afiliado, `schema.sql` Supabase, `vercel.json` com rewrites para o upload achatado (25 rewrites).

## 7. Arquivos do pacote para redeploy

`index.html`, `produto.html`, `admin.html`, `vercel.json`, `sitemap.xml`, `robots.txt`, `schema.sql`, `data/produtos.json`, `assets/js/app.js`, `assets/css/style.css`, `assets/video/hero-banner.mp4`, 20 imagens em `assets/img/`. Domínio em sitemap/robots é placeholder (`acharia.vercel.app`) — trocar após o deploy.

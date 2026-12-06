# Acharia — Vitrine de Afiliados Shopee (v2)

**Novo nome:** Acharia — *"Achadinhos escolhidos a dedo, para você."*
**URL de deploy (a definir no redeploy):** `https://acharia.vercel.app` (placeholder — atualizar após o deploy)
**Stack:** site estático (HTML + CSS + JS, sem build), dados em `data/produtos.json`, fontes Google Fonts (Fraunces + Inter).

## O que é

Vitrine de curadoria de moda feminina na Shopee. 20 produtos verificados (preço ≤ R$ 50, link de afiliado confirmado), todos com foto. Compra acontece na Shopee — o site só apresenta e encaminha.

## Estrutura

```
index.html              Home: hero com vídeo, destaques (carrossel), até R$50, looks, por ocasião, catálogo, novidades, como funciona
produto.html            Página do produto (CTA fixo no mobile, complete o look, relacionados)
admin.html              Painel admin (login real, CRUD, banner, exportar/importar JSON)
assets/css/style.css    Design system v2 (navy #0F2A43 + creme #FAF7F2 + dourado #C9A86A)
assets/js/app.js        Catálogo, busca, filtros, looks, carrossel, vídeo do hero, cliques
assets/img/             20 fotos de produto (15 originais Shopee + 5 geradas fiéis ao produto) + hero-poster.jpg
assets/video/           hero-banner.mp4 (6s, 720p, 1,3 MB, mudo, em loop)
data/produtos.json      Catálogo (20 produtos, 3 looks, banner, categorias)
vercel.json             Rewrites para o upload achatado da Vercel (25 rewrites)
sitemap.xml / robots.txt  SEO (domínio placeholder acharia.vercel.app — trocar após o deploy)
schema.sql              Schema Supabase (fase futura)
DESIGN.md               Pesquisa de referências + especificação de design
CATALOGO.md             Fontes de cada produto, rejeitados, gaps
MUDANCAS.md             O que mudou vs v1
TESTES.md               Testes executados
```

## Rodar localmente

```bash
cd ~/workspace/vynel-shop-v2
python3 -m http.server 8000
# abrir http://localhost:8000/
```

## Deploy na Vercel (Vercel Drop, como na v1)

1. Abrir https://vercel.com/new → conta `wellisondasilva01-hash` (login via Google).
2. Escolher "Deploy" por upload de arquivos e enviar TODOS os arquivos da pasta (o upload achata pastas — o `vercel.json` corrige com rewrites).
3. Arquivos para enviar: `index.html`, `produto.html`, `admin.html`, `vercel.json`, `sitemap.xml`, `robots.txt`, `data/produtos.json`, `assets/js/app.js`, `assets/css/style.css`, `assets/video/hero-banner.mp4`, as 20 imagens de `assets/img/`.
4. Confirmar o deploy e abrir a URL pública: verificar se os 20 produtos renderizam, se o vídeo do hero toca e se `…/data/produtos.json` retorna 200.

## Admin

Abrir `/admin.html`. No primeiro acesso, criar a senha (mín. 6 caracteres). A senha é guardada só como hash SHA-256 no navegador — nunca aparece no código. Permite: editar banner, adicionar/editar/excluir produtos, destacar/ocultar, exportar/importar o JSON. Para publicar as mudanças, exportar o JSON e substituir `data/produtos.json` no deploy.

## Regras do catálogo (nunca violar)

- Só entra produto com preço ≤ R$ 50,00 e link de afiliado `s.shopee.com.br` verificado no Portal.
- Nunca inventar preço, desconto, avaliação, vendas, depoimento ou "últimas unidades".
- 5 fotos foram geradas por IA para representar fielmente o produto anunciado (short fitness marrom, legging vinho, short saia branco, regata cut out marrom, top cropped branco) — as demais 15 são as fotos originais da Shopee. Isso está declarado no rodapé.

## Pendências (dependem do usuário / navegador ao vivo)

1. **Faltam 5 produtos para a meta de 25.** Só foi possível verificar 20 sem inventar nada. Categorias zeradas: conjuntos, saias, bolsas, calçados, acessórios. Opção: verificar as 5 bolsas candidatas (A1–A5) no Portal do Afiliado com navegador ao vivo — ver `CATALOGO.md` ("Gaps").
2. **Nome:** `@acharia`, `acharia.com.br` e busca no INPI ainda precisam ser conferidos antes do lançamento.
3. **Domínio:** `acharia.vercel.app` é placeholder em `sitemap.xml`/`robots.txt` — trocar pelo domínio real após o deploy.
4. **Git:** projeto ainda sem repositório Git conectado (deploy via Vercel Drop, como na v1).
5. **Validação visual real:** o Chromium local não inicia neste ambiente (política WebGL), então a conferência visual foi estrutural (HTTP 200, sintaxe JS, IDs, rewrites). Conferir no celular após o deploy.

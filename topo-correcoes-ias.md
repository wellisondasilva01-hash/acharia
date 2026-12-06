# Correções da revisão das IAs — topo novo (ChatGPT + Gemini)

Data: 2026-12-06. Nada deployado (só local). A mudança continua sendo SÓ o topo.

## 1. Círculos de categoria SEMPRE visíveis (exigência das duas IAs)
- Arquivo: `index.html`, função `aplicar()` (o nº da linha divergia entre as IAs — ChatGPT dizia ~442-450, Gemini dizia 268; no arquivo real a lista está na linha ~443).
- Removido `'secao-categorias'` da lista de seções ocultadas com filtro ativo. A lista ficou:
  `['hero', 'secao-destaques', 'secao-para-voce', 'secao-ate-50', 'secao-looks', 'secao-ocasiao', 'secao-novidades']`
- Comentário acima da lista atualizado para registrar que os círculos ficam sempre visíveis.
- A ordem no HTML NÃO foi mexida: 1. Círculos, 2. Hero, 3. Destaques...
- Comportamento final: home = hero e círculos visíveis; busca/categoria/ocasião/preço = hero oculto, círculos visíveis; "Ver tudo" = ambos visíveis.
- Validado: `grep secao-categorias` só encontra a definição da seção (linha 52) — não aparece em nenhuma regra de ocultação.

## 2. Texto do hero apertado em celular 360px (correção exata do Gemini)
- Arquivo: `assets/css/style.css`, regras base do `.hero-content` (mobile, <768px).
- Aplicado exatamente como o Gemini passou:
  - `.hero-content { padding: 12px 12px; min-width: 0; overflow: hidden; }`
  - `.hero-content .eyebrow { font-size: 10px; line-height: 1.3; margin-bottom: 4px; }`
  - `.hero-content h1 { font-size: 19px; line-height: 1.15; margin-bottom: 8px; }`
  - `.hero-link { min-height: 40px; font-size: 13px; white-space: nowrap; }`
- Os breakpoints maiores NÃO foram tocados: tablet (≥768px) continua com padding 28px 32px e h1 32px; desktop (≥1024px) continua com h1 40px — as media queries vêm depois no arquivo e continuam valendo.

## 3. Fallback da foto do hero (diagnóstico do Gemini)
- Arquivo: `index.html`, `<img>` do hero (atributo `onerror` autocontido, sem depender de função externa).
- Lógica: na 1ª falha, remove o `<source>` do `<picture>` e troca para a outra imagem do hero (se estava na mobile, vai para a desktop e vice-versa); se a segunda também falhar, esconde a imagem e põe fundo azul-marinho sólido (`var(--navy)`) em `.hero-media`.
- Nenhuma imagem nova criada. As duas imagens existem: `hero-poster.jpg` (71 KB) e `hero-poster-mobile.jpg` (54 KB).

## Validação
- `node --check assets/js/app.js` OK; script inline do `index.html` extraído e `node --check` OK.
- Servidor local: `/`, `/produto.html`, `/assets/css/style.css`, `/assets/js/app.js`, `/data/produtos.json`, `/assets/img/hero-poster.jpg`, `/assets/img/hero-poster-mobile.jpg` — todos 200.
- Catálogo intacto vs git HEAD: 138 produtos, ids, links de afiliado e preços idênticos (0 alterações).
- Confirmado no código: `secao-categorias` fora de qualquer regra de ocultação; regras CSS do item 2 presentes no `style.css`; fallback do item 3 presente no `<img>` do hero.

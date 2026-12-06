# Acessórios como última fileira horizontal — 2026-12-06

## O que mudou
A seção **Acessórios** (`secao-acessorios`) foi movida de depois de Destaques para
**depois de Novidades** — agora é a **última** das seções de rolagem horizontal
da home. Só a posição mudou: mesmo título, subtítulo, `grid-acessorios`,
setas e "Ver tudo →" (filtra para a categoria Acessórios). Nenhuma outra
seção foi reordenada e nada do conteúdo mudou.

## Seções de rolagem horizontal identificadas (fileiras com "role para o lado")
1. **Destaques** (`secao-destaques`, carrossel com pílulas)
2. **Achadinhos até R$ 50** (`secao-ate-50`, vitrine-linha)
3. **Novidades** (`secao-novidades`, vitrine-linha)
4. **Acessórios** (`secao-acessorios`, vitrine-linha) — ÚLTIMA

Não são rolagem horizontal e não entraram na ordenação: Categorias (círculos),
Hero, Shop the Look (`secao-looks`), Por ocasião (tiles), Todos os produtos
(grade) e Como funciona.

## Ordem final de todas as seções na home
1. Categorias (círculos)
2. Hero
3. Destaques
4. Achadinhos até R$ 50
5. Shop the Look
6. Por ocasião
7. Todos os produtos (grade, 138 produtos)
8. Novidades
9. **Acessórios** ← última fileira horizontal
10. Como funciona

## Coerência verificada
- Lista de seções ocultadas com filtro ativo em `aplicar()` (linha 443):
  `['hero', 'secao-destaques', 'secao-acessorios', 'secao-ate-50',
  'secao-looks', 'secao-ocasiao', 'secao-novidades']` — `secao-acessorios`
  continua nela; `secao-categorias` não está em nenhuma regra de ocultação
  (círculos sempre visíveis, como o dono pediu).
- Render da seção intacto: `renderGrid(grid-acessorios,
  ordenarVitrine(visiveis.filter(p => p.categoria === 'acessorios')))` +
  `ligarCarrossel('grid-acessorios', ...)`; `verTudo('acessorios')` continua
  filtrando a grade para a categoria.
- Zero referências restantes a `secao-para-voce` / "Mais para você" em
  HTML, JS, CSS e JSON.
- Sem CSS dependente da ordem das seções (nenhum seletor de ordem sobre
  essas sections).

## Validação
- `node --check` OK em `assets/js/app.js` e no script inline do `index.html`.
- Servidor local: home, produto, CSS, JS, JSON e hero-poster — todos 200.
- Ordem conferida no HTML servido (não só no arquivo): Destaques →
  Achadinhos até R$ 50 → Novidades → **Acessórios** (antes de Como funciona).
- Catálogo intacto vs git HEAD: 138 produtos, ids, links de afiliado e
  preços idênticos. Acessórios: **26 produtos**, todos com imagem, preço e
  link de afiliado.

## Arquivos alterados
- `index.html` (só a posição do bloco `secao-acessorios` — removido de
  depois de Destaques e inserido depois de `secao-novidades`).
- Nada foi deployado (o deploy é feito pelo agente pai).

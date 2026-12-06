# Seção "Acessórios" no lugar de "Mais para você"

## O que mudou
- A seção **"Mais para você"** foi removida da home. No lugar dela, no **mesmo lugar** (depois de Destaques, antes de "Achadinhos até R$ 50"), entrou a seção **"Acessórios"**.
- **Ordem da home intacta, sem reordenar nada:** Destaques continua sendo a primeira vitrine → Acessórios → Achadinhos até R$ 50 → Looks → Por ocasião → Todos os produtos → Novidades → Como funciona.
- A seção nova segue o mesmo visual das outras vitrines: título "Acessórios", subtítulo "O detalhe que fecha o look.", cards compactos em linha horizontal com rolagem + setas, e botão **"Ver tudo →"** ao lado do título.
- O "Ver tudo" da seção nova filtra a grade "Todos os produtos" para a categoria Acessórios (mesmo comportamento do "Ver tudo" das outras seções: filtra na mesma página e rola até a grade). Implementado como novo ramo em `verTudo('acessorios')`, que define o filtro de categoria como `acessorios` — igual ao padrão já usado pelo "Ver tudo" de "Achadinhos até R$ 50".
- Com filtro manual ativo (busca, categoria, ocasião, preço), a seção some junto com as demais vitrines (lista em `aplicar()` trocou `secao-para-voce` por `secao-acessorios`). Os **círculos de categorias não foram mexidos** e continuam sempre visíveis.
- A seção "Todos os produtos" continua com os 138 produtos — não mexida.
- Dois comentários antigos que citavam "Mais para você" foram atualizados (em `assets/js/app.js` e `assets/css/style.css`).

## Contagem
- **26 produtos** na seção "Acessórios" — exatamente os 26 da categoria `acessorios` no catálogo, nenhum de outra categoria, nenhum faltando, todos com imagem, preço e link de afiliado.
- Catálogo intacto vs git HEAD: 138 produtos, ids, links de afiliado e preços idênticos.

## Arquivos alterados
- `index.html` (seção, render, `verTudo`, lista de ocultar)
- `assets/js/app.js` (só um comentário)
- `assets/css/style.css` (só um comentário)

## Validação
- `node --check` OK em `assets/js/app.js` e no script inline do `index.html`.
- Servidor local: home, produto, CSS (`style.css?v=2`), JS, JSON e foto do hero — todos 200.
- Na home servida: nenhuma ocorrência de "Mais para você"; seção `secao-acessorios` presente com título, `grid-acessorios` e `data-ver-tudo="acessorios"`; ordem destaques < acessórios < ate-50 confirmada.
- "Ver tudo" de Acessórios: `aplicarFiltros` filtra por `p.categoria === 'acessorios'` (ramo genérico, categoria presente no mapa `CATEGORIAS`) → 26 produtos, título "Acessórios".

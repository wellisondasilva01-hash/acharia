# Adição dos 90 produtos da busca da madrugada — 2026-12-06

**Status: PRONTO PARA DEPLOY (não deployado).** Catálogo passou de 48 → **138 produtos**.
Fonte da verdade: `novos-produtos-madrugada-2026-12-06.md` (busca no Portal logado Mikaela Silva / imported_brasil, 03:29–05:04). O deploy é feito pelo agente pai (`git push origin master:main`).

## Quantidade por categoria (90 novos)

| Categoria | Novos | Total na loja |
|-----------|-------|---------------|
| Vestidos | 10 | 28 |
| Blusas | 10 | 16 |
| Calças | 10 | 14 |
| Conjuntos | 10 | 13 |
| Saias | 11 (incl. AH10 saída de praia) | 14 |
| Bolsas | 10 | 14 |
| Calçados | 10 | 13 |
| Acessórios | 19 (incl. AH1–AH9) | 26 |
| **Total** | **90** | **138** |

"Achadinhos até R$ 50" é categoria virtual (preço ≤ R$ 50), não categoria de produto: os 10 achadinhos foram mapeados para saias (AH10) e acessórios (AH1–AH9).

**Mix de preço mantido como no md:** 64 até R$ 50,00 (comissão > 10%) e 26 acima de R$ 50,00 (comissão > 15%).

## O que foi feito

1. **Fotos — 90/90 geradas e conferidas visualmente** (900×1200, JPEG progressivo q80–85, roupa sempre em modelo, acessório em uso/na modelo, sem texto nem marca d'água). 23 subagentes em paralelo por categoria; as últimas 4 (AC10, AH5, AH10, CA10) atrasaram por rate limit HTTP 429 da API de imagens e foram concluídas na 2ª tentativa. Arquivos em `assets/img/<id>.jpg`.
2. **Catálogo** — 90 produtos anexados a `data/produtos.json` com preço, comissão %, avaliação, vendas e link de afiliado **exatos do md**; `imagem: null`, `imagem_local` apontando o arquivo, `imagem_gerada: true`, `foto_modelo: true`, `destaque: false`, `visivel: true`, `preco_anterior: null`, `marca: null`, **sem `cores`** em nenhum dos 90 (o Portal não exibiu as cores — regra de cores do usuário: sem cor verificada, sem variação). As cores dos 21 produtos antigos (com `cor_inicial` etc.) **não foram tocadas**.
3. **Ordenação** — `ordenarVitrine` em `assets/js/app.js` agora ordena por escore = avaliação × log10(vendas+10) após foto-em-modelo e roupa. Testado com o catálogo cheio: top 10 da vitrine são todos produtos com milhares de vendas e **0 itens com menos de 200 vendas no top 20**. O pill "Mais Vendidos" já pré-ordena por vendas, então itens de poucas vendas não aparecem lá. Nenhum dos 90 foi marcado como destaque.
4. **vercel.json** — 90 rewrites adicionados (158 → **248**).
5. **Limpeza de nomes** — 3 nomes do md vinham com barras invertidas e texto duplicado do título da Shopee; limpos só na exibição (o `id` não muda):
   - C7: "CALÇA JOGGER FEMININA MOLITOM GROSSO CINTUTRA ALTA/INVERNO\ FANELADO" → "Calça Jogger Feminina Moletom Grosso Cintura Alta Inverno Flanelado" (typos corrigidos: Molitom→Moletom, Cintutra→Cintura, Fanelado→Flanelado).
   - C8: "Calca Tule Saia de Praia Bolinha Saida de Praia\SAIDA DE PRAIA\ PISINA" → "Calça Tule Saia de Praia Bolinha Saída de Praia".
   - SA3: "Pareô Liso CURTA Com Babado Lenço MODA PRAIA\ ELEGANTE\ VERAO (pareô/saia" → "Pareô Liso Curto com Babado Lenço Moda Praia Elegante Verão".
6. **Arquivos temporários** — 16 arquivos `media-generation-*.json` (metadados da geração de imagem, não referenciados) removidos de `assets/img/`.

## Duplicatas — 0 repetidas

Conferido cada um dos 90 contra os 48 do catálogo + os 15 de `novos-15-produtos-2026-12-06.md` + os 13 de `novos-30-produtos-2026-12-06.md`, por nome, item ID e link de afiliado. As 2 duplicatas excluídas no arquivo-fonte **não estão** na lista final, e os substitutos **estão** (VS1 — vestido 3 marias, R$ 105,00; BS1 — kit 3 bolsas, R$ 55,99). Validação final: 0 ids duplicados, 0 links duplicados.

## Itens com poucas vendas — 57 de 90 têm < 200 vendas totais

**Nenhum foi excluído** (o usuário aprovou o deploy da lista), **nenhum está como destaque** e a ordenação não os favorece (ver item 3). Os piores casos: AC5 (2 vendas), B4 (4), B10 (4), CJ5 (5), AH10 (5), AH7 (7), AH6 (8), V8 (9), AC4 (10), B7 (10), CJ10 (11), C5 (11), AC3 (11), AC6 (12), V6 (13), SA5 (13), AC2 (13), BO9 (16), V10 (16), CA1 (16), CA5 (19).

Lista completa por categoria:

- **Vestidos (9):** V1 140, V2 149, V3 132, V6 13, V7 39, V8 9, V9 84, V10 16, VS1 55.
- **Blusas (7):** B2 70, B3 35, B4 4, B5 53, B6 52, B7 10, B10 4.
- **Calças (5):** C3 78, C4 60, C5 11, C6 37, C8 169.
- **Conjuntos (6):** CJ2 145, CJ5 5, CJ7 29, CJ8 33, CJ9 25, CJ10 11.
- **Saias (7):** SA2 173, SA4 48, SA5 13, SA6 62, SA9 143, SA10 51, AH10 5.
- **Bolsas (4):** BO4 148, BO5 53, BO8 90, BO9 16.
- **Calçados (5):** CA1 16, CA2 39, CA4 151, CA5 19, CA9 130.
- **Acessórios (14):** AC1 96, AC2 13, AC3 11, AC4 10, AC5 2, AC6 12, AH2 118, AH3 71, AH4 22, AH5 66, AH6 8, AH7 7, AH8 56, AH9 27.

**Grupo acima de R$ 50 com vendas baixas (marcados para revisão no arquivo-fonte):** V1 140, V2 149, V3 132, B2 70, B3 35, C3 78 — mais BO9 (16 vendas, R$ 223,92), BO8 (90, R$ 149,99), SA10 (51, R$ 119,90), CA2 (39, R$ 95,45), CA4 (151, R$ 109,90), VS1 (55, R$ 105,00), SA6 (62, R$ 59,49). Recomendado: não destacar esses na vitrine nem em Pins até validarem vendas.

## Itens NÃO adicionados

**Nenhum.** Todos os 90 foram adicionados com foto, preço e link.

## Ressalvas

- **Cores das fotos geradas são ilustrativas.** O Portal não exibiu as cores reais dos 90, então as fotos mostram a cor escolhida pelo gerador — o `cores` fica vazio (sem variação clicável) e o rodapé da loja já informa que algumas fotos são geradas. Se o usuário quiser as cores reais, é preciso verificar cada produto na página da Shopee e preencher depois.
- **AH8** (choker signos prata): a foto tem um "925" minúsculo gravado na corrente — é a marcação do próprio produto (prata 925), não texto adicionado.
- **B5/B8:** as fotos trazem o texto da estampa do próprio produto ("Calma Caraio", "New York") — não é marca d'água.
- **B9:** a foto mostra só a variante onça (o produto é 3 em 1: onça/poá/listra).
- **CJ6/CJ9:** o calçado aparece levemente cortado na borda inferior; as peças estão totalmente visíveis.
- **Comissão informada = canal Shopee Vídeo** (não o total somado), conforme registrado no arquivo-fonte.
- O arquivo `novos-produtos-madrugada-2026-12-06.md` aparece como modificado no git porque o próprio worker da busca o atualizou de "EM ANDAMENTO" para "CONCLUÍDO" com os 90 itens — vai junto no commit do deploy.

## Validação (tudo antes de terminar)

- `data/produtos.json` válido: 138 produtos.
- `node --check assets/js/app.js`: OK.
- Servidor local: `/`, `/produto.html`, CSS, JS, JSON, vercel.json = 200; **todas as 234 imagens referenciadas = 200**, 0 falhas.
- 138 produtos com imagem, preço e link de afiliado; 0 ids/links duplicados; 0 produtos sem foto ("Foto em breve" só existe como fallback no código, nenhum produto o dispara).
- Top da vitrine e "Mais Vendidos" verificados com dados reais: nenhum item de poucas vendas no topo.

## Arquivos alterados (para o deploy)

- `data/produtos.json` (48 → 138 produtos)
- `vercel.json` (158 → 248 rewrites)
- `assets/js/app.js` (ordenação por escore)
- `assets/img/` (+90 arquivos `.jpg`)
- `novos-produtos-madrugada-2026-12-06.md` (atualizado pelo worker da busca)
- `adicao-90-produtos.md` (este resumo)

# Vynel Shop v2 — Catálogo verificado

> **Data:** 2026-12-06 · **Fonte:** apenas arquivos já existentes no disco — nenhum preço, comissão, avaliação, venda ou link foi inventado.
> **Regra aplicada:** só entra no catálogo produto com preço ≤ R$ 50,00 **e** link de afiliado `s.shopee.com.br` verificado no Portal do Afiliado (ou registrado na v1, que já era verificada). Campos sem registro em arquivo ficam `null` — nunca preenchidos por estimativa.
> **Resultado: 20 produtos verificados — abaixo da meta de 25.** Não foi possível chegar a 25 sem usar produtos reprovados ou não verificados (ver "Rejeitados" e "Gaps").

## Contagem por categoria

| Categoria | Produtos |
|---|---|
| Vestidos | 14 |
| Calças | 4 |
| Blusas | 2 |
| Conjuntos | 0 |
| Saias | 0 |
| Bolsas | 0 |
| Calçados | 0 |
| Acessórios | 0 |
| Achadinhos até R$ 50 (filtro) | 20 (todos) |
| **Total** | **20** |

## Catálogo

Legenda das fontes: **V1** = `~/workspace/vynel-shop/data/produtos.json` · **D2M** = `~/workspace/goals/pinterest-daily-pin-automation/hidden_files/dia-2-manha-2026-12-05.md` · **D2T** = `.../dia-2-tarde-2026-12-05.md` · **N06** = `~/workspace/shopee-afiliados/novos-achadinhos-2026-12-06.md` (seção "Verificação no Portal") · **MEM04** = `~/memory/2026-12-04.md` (preparação/publicação dos Pins 1–15, Portal Mikaela Silva / imported_brasil) · **BP** = `~/workspace/browser_products/*.json` (imagem CDN + marca/preço de oferta) · **ORIG** = `~/workspace/pinterest-pins/original/` (foto original baixada da Shopee).

| # | ID | Nome | Cat. | Preço | Comissão | Avaliação | Vendas | Link afiliado | Foto | Fonte dos campos |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | `calca-pantalona-duna-elisjeans` | Calça Pantalona Feminina Cintura Alta Tecido Duna | calças | R$ 27,99 | 13,6% | 4,7 | 7 mil+/mês | `8fUThgYymc` | CDN | V1 + N06 (Portal 2026-12-06: R$ 27,99, 13,6%, 7mil+/mês; preço de agregador R$ 29,90 descartado — vale o Portal) |
| 2 | `short-fitness-canelado-marrom` | Short Fitness Canelado Marrom | calças | R$ 19,99 | 10% | 4,6 | 20 mil+/mês | `20xYzuA9J9` | placeholder | V1 (preço/link/avaliação) + D2T (comissão 10%, vendas 20mil+/mês) |
| 3 | `calca-legging-canelada-vinho` | Calça Legging Canelada Premium Vinho | calças | R$ 45,90 | 19% | 4,8 | 10 mil+/mês | `9AQjXB2N7r` | placeholder | V1 + D2T (preço reconfirmado no anúncio: R$ 45,90, não R$ 47,89 da shortlist) |
| 4 | `vestido-midi-canelado-preto-fenda` | Vestido Midi Canelado Preto com Fenda | vestidos | R$ 28,99 | — | — | — | `7Kz3rveO0u` | local + CDN | V1 + MEM04 (Pin 5; preço/link) + BP (CDN `820me-mobvutqdf9qbdb`, marca D'Belle). Comissão/avaliação/vendas exatas **não registradas** em arquivo → null |
| 5 | `vestido-canelado-rosa-pink` | Vestido Canelado Rosa Pink | vestidos | R$ 30,07 | — | — | — | `6fjN70OpGO` | local + CDN | V1 + MEM04 (Pin 7; preço/link, marca LINDOKA, CDN `820m7-mpxmuee9i9z528`). Comissão/avaliação/vendas → null |
| 6 | `vestido-curto-preto-basico` | Vestido Curto Preto Básico | vestidos | R$ 34,50 | 17% | 4,9 | 1 mil+/mês | `6VPww2Map9` | local + CDN | V1 + MEM04 (Pin 14; comissão 17%, 1mil+, 4,9, marca Mig Rouparia, CDN `7r98o-man68bkisdfd5a`) |
| 7 | `vestido-longo-canelado-preto` | Vestido Longo Canelado Preto | vestidos | R$ 23,52 | 17% | 4,6 | 2 mil+/mês | `6VPww5luuU` | local + CDN | V1 + MEM04 (Pin 15; comissão 17%, 2mil+, 4,6, marca Modas lobizz, CDN `820m8-mr0ybimidnuv4f`) |
| 8 | `vestido-curto-camponesa-vermelho` | Vestido Curto Camponesa Vermelho | vestidos | R$ 46,05 | — | — | — | `5VXPgYlMjV` | local + CDN | V1 + MEM04 (Pin 2; preço com cupom R$ 46,05, marca GOZYNF, CDN `81z1k-mhkgczexz9j555`). Comissão/avaliação/vendas → null |
| 9 | `vestido-midi-canelado-marrom` | Vestido Midi Canelado Marrom | vestidos | R$ 28,97 | 17% | 4,5 | 2 mil+/mês | `LpJadCYVq` | local + CDN | V1 + MEM04 (Pin 13; comissão 17%, 2mil+, 4,5, marca BELLA BOUTIQUE-LTDA, CDN `820ll-mobvutq4esjqbb`) |
| 10 | `vestido-regata-azul-floral` | Vestido Regata Azul Floral | vestidos | R$ 42,90 | 13% | 4,6 | 2 mil+/mês | `30q4lPEVKN` | local + CDN | V1 + MEM04 (Pin 11; comissão 13%, 2mil+, 4,6, marca JBN Confeccao, CDN `820m9-mu3vwvo0atj62b`) |
| 11 | `vestido-curto-marrom` | Vestido Curto Marrom | vestidos | R$ 34,38 | **16%** | 4,8 | 2 mil+/mês | `1CTBvpW2I` | local + CDN | V1 + MEM04 (Pin 12; comissão **16%**, 2mil+, 4,8, marca Amora Verde, CDN `820lc-mp9vxnss13i9b1`) |
| 12 | `vestido-curto-estampado-floral` | Vestido Curto Estampado Floral | vestidos | R$ 38,99 | — | — | — | `70MDVcNYaU` | local + CDN | V1 + MEM04 (Pin 9; preço/link, marca Damaviê, CDN `820lf-mtslzj46f2f696`). Comissão/avaliação/vendas → null |
| 13 | `vestido-midi-suplex-preto-floral` | Vestido Midi Suplex Preto Floral | vestidos | R$ 47,52 | — | — | — | `6q2nJJOBvR` | local + CDN | MEM04 (Pin 8; preço de oferta R$ 47,52, marca Is Modas, link) + BP (CDN `820mg-muywfkw4gu0z79`, itemId 58261469125). Passou nos gates do Portal em 04/12 (lista dos 10: >300/mês, ≥10%, ≥4,5), mas os valores exatos **não foram registrados** → null |
| 14 | `vestido-midi-laco` | Vestido Midi com Laço e Fenda Lateral | vestidos | R$ 31,99 | 11% | 4,7 | 4 mil+/mês | `30q5zPG2mM` | local + CDN | D2M (Pin 17; Tua moda Brasil, CDN `820m6-mw1rm6nyl3pcfb`, ORIG `vestido17-midi-laco-tua-moda.jpg`) |
| 15 | `vestido-nina-gola-alta` | Vestido Nina Gola Alta Assimétrico Vazado e Fenda | vestidos | R$ 32,99 | 10% | 4,9 | 4 mil+/mês | `5VXQy9bkE4` | local + CDN | D2M (Pin 18; MELFRE STORE, CDN `820la-mn9wbn308ao1e6`, ORIG `vestido18-nina-gola-alta-melfre.jpg`) |
| 16 | `vestido-midi-floral-preto-bolso` | Vestido Midi Floral Preto com Bolso e Fenda Lateral | vestidos | R$ 29,99 | 11% | 4,5 | 3 mil+/mês | `1Lhs0YqKp7` | local + CDN | D2M (Pin 19; Tua moda Brasil, CDN `820lo-mvco5c8gw2df47`, ORIG `vestido19-midi-bolso-tua-moda.jpg`) |
| 17 | `vestido-manga-princesa-tubinho-marrom` | Vestido Manga Princesa Tubinho com Bojo Marrom | vestidos | R$ 44,90 | 10% | 4,9 | 2 mil+/mês | `2VtpOuGNi0` | local + CDN | D2M (Pin 20; RRM MODAS, CDN `81z1k-mgpkcapi1hc470`, ORIG `vestido20-manga-princesa-rrm.jpg`) |
| 18 | `short-saia-academia-branco` | Short Saia Academia Feminino Branco | calças | R$ 25,19 | 11% | 4,9 | 8 mil+/mês | `80Em9AyMl7` | placeholder | D2T (Pin 23; preço reconfirmado R$ 25,19, não R$ 25,99 da shortlist). Foto original existe só com nome genérico em `browser_downloads/sess-2924604734/` — sem correspondência segura → placeholder |
| 19 | `blusa-regata-cut-out-marrom` | Blusa Regata Cut Out Marrom | blusas | R$ 35,00 | 13% | 4,9 | 1 mil+/mês | `5LE0yKu2y4` | placeholder | D2T (Pin 24; vendas Portal 1mil+/mês — a shortlist dizia 347, vale o Portal). Sem foto verificável → placeholder |
| 20 | `top-cropped-frente-unica-branco` | Top Cropped Frente Única Branco | blusas | R$ 37,99 | 26% | 4,9 | 5 mil+/mês | `W8lDWJhOH` | placeholder | D2T (Pin 25, reposição; maior comissão do catálogo). Sem foto verificável → placeholder |

Notas sobre campos `null`:
- **Comissão/avaliação/vendas `null` (Pins 4, 5, 8, 12, 13):** esses 5 vestidos do dia 1 passaram nos gates do Portal em 04/12 (todos >300 vendas/mês, comissão total ≥10%, avaliação ≥4,5, segundo o registro da lista dos 10), mas os valores individuais não foram anotados em nenhum arquivo. Não foram estimados.
- **Marca `null` (short fitness, legging vinho, short saia, blusa regata, top cropped):** loja não registrada nos arquivos-fonte.
- **Correção aplicada — Pin 12:** a comissão é **16%** (MEM04: "commission 16% (R$5,50)"), não 17%. O resumo repassado na tarefa citava "Pin 12: R$ 28,97, 17%" — esse conjunto de valores (R$ 28,97 / 17% / 2mil+ / 4,5) pertence na verdade ao **Pin 13** (vestido midi canelado marrom). E os valores "R$ 42,90, 13%, 2mil+, 4,6" citados como "Pin 10" pertencem ao **Pin 11** (vestido regata azul floral); o Pin 10 real é o Vestido Midi Verde Menta, R$ 58,40 — rejeitado por preço (abaixo).
- **Preço da pantalona:** vale o Portal (R$ 27,99), não o agregador (R$ 29,90).

## Cobertura de imagens

- **Com foto real: 15 de 20 (75%)** — 14 com `imagem_local` (originais copiados para `~/workspace/vynel-shop-v2/assets/img/`, verificados como JPEG válidos) + 1 só com CDN (pantalona).
- **Com placeholder elegante: 5 de 20 (25%)** — `short-fitness-canelado-marrom`, `calca-legging-canelada-vinho`, `short-saia-academia-branco`, `blusa-regata-cut-out-marrom`, `top-cropped-frente-unica-branco`.
- As fotos dos produtos 21–25 (tarde do dia 2) existem em `~/workspace/browser_downloads/sess-2924604734/` com nomes genéricos (`browser-download-...-3-....jpeg` a `-7-....jpeg`) sem mapeamento seguro produto↔arquivo — **não foram atribuídas** para não colocar a foto de um produto em outro.
- Nenhuma foto de produto diferente foi atribuída a nenhum item.

## Looks completos (combos com produtos do catálogo)

1. **Look Treino — "Academia completa"** — `calca-legging-canelada-vinho` (R$ 45,90) + `top-cropped-frente-unica-branco` (R$ 37,99). Total: R$ 83,89. Legging canelada vinho + top cropped branco: conjunto de treino.
2. **Look Dia a dia — "Pantalona + regata"** — `calca-pantalona-duna-elisjeans` (R$ 27,99) + `blusa-regata-cut-out-marrom` (R$ 35,00). Total: R$ 62,99. Pantalona de cintura alta + regata cut out: look casual que vai do dia a dia ao trabalho.
3. **Look Academia leve — "Short saia + top"** — `short-saia-academia-branco` (R$ 25,19) + `top-cropped-frente-unica-branco` (R$ 37,99). Total: R$ 63,18. Short saia branco + top cropped branco: treino / dia a dia.
- Limitação: os looks só usam calças + blusas porque o catálogo não tem nenhum acessório, bolsa ou calçado verificado para completar os looks de vestido — ver "Gaps".

## Rejeitados (não entram no catálogo)

| Produto | Preço | Motivo | Fonte |
|---|---|---|---|
| Vestido Midi Manga Princesa (GOZYNF, Pin 1) | ~R$ 59,49 (derivado: comissão R$ 13,98 ÷ 23,5%) | Preço > R$ 50 | MEM04 (7mil+/mês, 23,5%, 4,8; preço exato não registrado — o valor é derivado, não medido; mesmo com margem de erro, a ordem de grandeza passa de R$ 50) |
| Vestido Midi Rodado Evangélico Chocolate (Pin 3) | R$ 55,00 | Preço > R$ 50 | MEM04 |
| Vestido Plus Size Verde (Pin 4) | R$ 60,99–63,99 | Preço > R$ 50 | MEM04 |
| Vestido Curto Rodado Camponesa Azul claro floral, Yudis (Pin 6) | R$ 56,56 com cupom | Preço > R$ 50 | MEM04 |
| Vestido Midi Verde Menta (Pin 10) | R$ 58,40 com cupom | Preço > R$ 50 | MEM04 |
| Vestido Midi Linho Elegante (Pin 16) | R$ 64,50 | Preço > R$ 50 | D2M (11%, 6mil+, 4,9 — comissão ok, preço não) |
| Vestido Midi Linho — reserva R1 (Anabystore) | R$ 69,90 | Preço > R$ 50 | D2M |
| Vestido — reserva R2 (ISA BASSI) | R$ 59,90 | Preço > R$ 50 | D2M |
| Vestido Midi 100% Algodão com bolsos (Donna Ve) | R$ 37,99 | Comissão 1,5% (R$ 0,57) — reprovado no Portal, gate >10% | N06 |
| Cropped Com Renda (Sthe Fashion) | R$ 34,80 | Comissão 1,5% (R$ 0,52) — reprovado no Portal, gate >10% | N06 |
| Calça Legging Froog com bolso (L1) | R$ 49,99 | Comissão 9% — abaixo do gate de 10% | D2T (descarte conhecido) |
| Top academia sustentação suplex (L4) | R$ 23,99 | Comissão redes sociais 7% — abaixo do gate | D2T |
| Conjunto Academia Calça Legging + Top (L5) | R$ 48,00 no anúncio | Comissão redes sociais 3% — abaixo do gate | D2T |
| Conjunto Top + Calça Legging (reposição) | R$ 49,90 | Avaliação 0 | D2T |
| Bolsa Transversal Tactel (A1) | R$ 43,36 | Sem verificação no Portal: sem comissão e sem link de afiliado | Shortlist dia 2 (candidato, nunca verificado) |
| Bolsa Transversal Matelassê creme (A2) | R$ 49,49 | Sem verificação no Portal: sem comissão e sem link de afiliado | Shortlist dia 2 |
| Bolsa Meia Lua Santucci preta (A3) | R$ 28,00 | Sem verificação no Portal: sem comissão e sem link de afiliado | Shortlist dia 2 |
| Bolsa de Praia Grande (A4) | R$ 29,70 | Sem verificação no Portal: sem comissão e sem link de afiliado | Shortlist dia 2 |
| Bolsa Baguete de Ombro (A5) | R$ 31,91 | Sem verificação no Portal: sem comissão e sem link de afiliado | Shortlist dia 2 |
| Conjunto Fitness Yoga Top + Shorts (V1) | R$ 56,99 | Preço > R$ 50 e sem verificação no Portal | Shortlist dia 2 |
| Conjunto Alfaiataria Short e Blusa Peplum (V2) | R$ 79,50 | Preço > R$ 50 e sem verificação no Portal | Shortlist dia 2 |

## Gaps — categorias com 0 produtos verificados

- **Conjuntos (0):** os 3 conjuntos conhecidos foram todos rejeitados — 2 por comissão (3% e avaliação 0) e 2 por preço > R$ 50. Nenhum conjunto verificado e aprovado existe nos arquivos.
- **Saias (0):** nenhum produto de saia aparece em nenhuma fonte verificada (o "short saia" é um short, classificado em calças como na v1).
- **Bolsas (0):** 5 candidatas na shortlist do dia 2 (A1–A5), mas nenhuma passou pelo Portal — sem comissão confirmada e sem link de afiliado. O lote da noite do dia 2 (19h, 5 acessórios) foi cancelado com a pausa da automação BR e nunca aconteceu.
- **Calçados (0):** nenhum produto verificado em nenhuma fonte.
- **Acessórios (0):** nenhum produto verificado em nenhuma fonte.
- **Para chegar a 25+ produtos:** faltam **5 produtos**. Opções sem inventar nada: (a) verificar as 5 bolsas A1–A5 no Portal (se passarem no gate de comissão, entram e a categoria bolsas sai do zero); (b) buscar novos produtos no Portal com os filtros duros (>300/mês, ≥10%, ≥4,5, ≤R$ 50), priorizando conjuntos, saias, calçados e acessórios; (c) re-verificar o Pin 1 (manga princesa GOZYNF) — só entra se o preço real no Portal for ≤ R$ 50, o que o cálculo da comissão (R$ 13,98 a 23,5%) não sustenta.

## Arquivos entregues

- `~/workspace/vynel-shop-v2/data/produtos.json` — catálogo v2 (20 produtos, JSON validado: ids únicos, todos ≤ R$ 50, todos com link `s.shopee.com.br`).
- `~/workspace/vynel-shop-v2/assets/img/` — 14 fotos originais verificadas (JPEG válidos, conferidos com `file`).
- `~/workspace/vynel-shop-v2/CATALOGO.md` — este documento.
- Nome da loja no JSON: `"NOVA LOJA"` (TBD, conforme instruído).

# Variações de cor — fotos reais por cor

Data: 2026-12-06. Sem deploy (o deploy é feito pelo agente pai via git push).

## Resultado: 57 de 57 cores com foto real — 0 pendentes

- **46 variantes geradas** por edição da foto atual do produto (mesmo produto, mesma modelo, mesma pose, mesmo cenário — só a cor da peça muda), em 15 subagentes em paralelo (máx. 4 gerações cada).
- **11 variantes reutilizam a foto atual** porque a cor pedida JÁ É a cor da foto: vestido-branco (Branco), blusa-canelado (Branco), blusa-suplex (Branco), brinco-ondulado (Dourado), brinco-ear-cuff (Dourado), cinto (Dourado), sandália (Nude), conjunto calça+blusa (Nude), saia-midi (Preto), bolsa transversal (Bege), kit praia (Cáqui).
- **2 produtos com 1 cor só NÃO têm variante** (não faz sentido escolher): conjunto-bella-cor-branco e cropped-top-branco-academia — a seção de cores fica escondida na página deles (ver JS abaixo).

## Por produto (variantes geradas)

| Produto | Cores geradas |
|---|---|
| vestido-branco-reveillon | Amarelo |
| blusa-canelado-baby-look-branca | Preto, Verde Militar, Nude, Azul Claro, Rosa Bebê, Amarelo Claro, Marrom, Lilás |
| blusa-suplex-fivela-dourada | Preto, Off-white, Nude, Vermelho, Marrom Café |
| brinco-ondulado-dourado | Prata |
| brinco-ear-cuff-gota | Prata |
| cinto-dourado-corrente | Prata |
| saia-tule-praia | Preto (tule todo preto), Branco (tule todo branco) |
| sandalia-rasteirinha-percata | Preto, Vermelho, Azul Bebê |
| conjunto-calca-blusa-verao | Vermelho, Verde Militar, Lilás, Azul Escuro, Vinho, Preto, Rosa, Marrom (as 2 peças mudam juntas) |
| saia-midi-fenda-bolso | Branco, Cinza, Verde Oliva, Azul Royal, Vermelho, Marrom, Verde Militar (só a saia muda; camisa e tênis ficam brancos) |
| bolsa-transversal-pequena | Branco, Preto, Marrom, Bege Claro (só a bolsa + alça mudam) |
| kit-bolsa-praia-palha | Rosa, Preto, Branco, Bege, Azul (bolsa + viseira de palha mudam juntas) |

## Retries (feitos pelo orquestrador)

- **brinco-ear-cuff-gota-cor-prata** e **cinto-dourado-corrente-cor-prata**: a 1ª tentativa de cada um foi descartada porque o enquadramento tinha mudado (close mais fechado / modelo maior no quadro) e, no cinto, os elos estavam mais grossos. Refeitos com prompt reforçado para manter enquadramento/zoom exatos — 2ª versão aprovada (framing igual à original; no ear-cuff a faixa ficou levemente mais estreita que a original, aceitável).

## Código (JS)

- `assets/js/app.js` — `coresHTML()`: a seção de cores só aparece com **2+ cores** (antes aparecia com 1). Além disso, a **cor ativa inicial agora é a da foto principal** (`imagem_local`), não a primeira da lista — antes, ex.: a blusa canelado mostrava "Cor: Preto" com a foto branca. O mecanismo de troca (`ligarCoresProduto`, `data-imagem`) já existia e foi mantido.
- `data/produtos.json` — cada cor ganhou `"imagem": "assets/img/<id>-cor-<slug>.jpg"`.
- `vercel.json` — **+57 rewrites** (de 56 para 113), um por variante.

## Validação

- JSONs válidos (`data/produtos.json`, `vercel.json`); `node --check` em `app.js` OK.
- Servidor local: **62 URLs com 200 e 0 falhas** (home, produto, CSS, JS, JSON + 57 imagens de variante).
- Conferência visual por amostragem (orquestrador): blusa-canelado Preto, conjunto Vermelho, kit praia Azul, saia tule Branco — cor certa, resto idêntico. Todos os 15 geradores conferiram visualmente as suas antes de salvar.
- Intermediários `media-generation-*` removidos da pasta `assets/img` (0 restantes).

## Ressalvas (variação normal da edição por IA)

- Tons podem sair levemente mais vivos/claros que o hex (ex.: conjunto Vermelho mais alaranjado; vestido Amarelo num amarelo pastel mais claro que o #F5D90A vivo). A cor percebida corresponde ao pedido.
- Enquadramento pode variar levemente (um pouco mais aberto/fechado) entre variantes; modelo, pose, cenário e luz foram preservados.
- Off-white (suplex) e Bege Claro (bolsa) são mudanças sutis em relação à foto base — visíveis, mas próximas.
- No kit praia Azul e Branco, as alças de couro também ficaram da cor do kit (no Bege ficaram marrons como na original).

## O que conferir no celular depois do deploy

1. Abrir um produto com cores (ex.: blusa canelado, saia midi, conjunto) e tocar em cada bolinha de cor: a foto principal tem que trocar de verdade para aquela cor, e o nome da cor tem que atualizar.
2. A cor marcada ao abrir a página tem que ser a da foto que aparece.
3. Produtos de 1 cor só (conjunto Bella branco, cropped branco) NÃO mostram seção de cores.
4. Preços, comissões e links de afiliado não foram alterados.

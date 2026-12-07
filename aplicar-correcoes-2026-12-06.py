#!/usr/bin/env python3
"""Aplica no data/produtos.json: rename da loja, fix do metalizado,
preço do brinco e limpeza de títulos. NÃO inventa dados: cada título
novo usa só palavras já presentes no título original."""
import json, sys

PATH = 'data/produtos.json'
raw = open(PATH, encoding='utf-8').read()
d = json.loads(raw)
prods = {p['id']: p for p in d['produtos']}
assert len(prods) == 138, len(prods)

# --- 8. Rename da loja ---
assert d['loja']['nome'] == 'Acharia'
d['loja']['nome'] = 'Garimpos da Mi'

# --- 1. Vestido metalizado: foto real, sem cores ---
p = prods['vestido-midi-metalizado-verao']
assert p['link_afiliado'] == 'https://s.shopee.com.br/6VPzI0VUOs'
assert p['preco'] == 38.44
p['nome'] = 'Vestido Curto Metalizado Holográfico'
p['descricao'] = ('Vestido curto holográfico azul-lilás, frente única com '
                  'keyhole no busto e recortes na cintura. Brilho '
                  'holográfico para sair à noite.')
p['imagem_local'] = 'assets/img/vestido-metalizado-holografico-real.jpg'
p['imagem_gerada'] = False
p.pop('cores', None)
p.pop('cor_inicial', None)

# --- 3. Brinco ondulado dourado: 12,45 -> 17,99 (verificado ao vivo) ---
b = prods['brinco-ondulado-dourado']
assert b['preco'] == 12.45, b['preco']
b['preco'] = 17.99

# --- 5b. Títulos truncados/sujos: só cortar cauda truncada, tirar
# repetição/keyword stuffing, corrigir 'y' espanhol e caixa. ---
TITULOS = {
 'vestido-feminino-de-alca-canelado-basico-vestido-midi-vestid': ('Vestido Feminino De Alça Canelado Básico Vestido Midi Vestido Feminino De', 'Vestido Feminino de Alça Canelado Básico Midi'),
 'camisa-manga-longa-feminina-social-y-casual-listrada-em-crep': ('Camisa Manga Longa Feminina Social y Casual Listrada em crepinho blusinha', 'Camisa Manga Longa Feminina Social e Casual Listrada em Crepinho'),
 'conjunto-de-calca-fitness-empina-bumbum-feminino-academia': ('conjunto de calça fitness empina bumbum feminino academia', 'Conjunto de Calça Fitness Empina Bumbum Feminino Academia'),
 'vestido-feminino-midi-com-fenda-estampa-floral-verde-manga-b': ('Vestido Feminino Midi com Fenda Estampa Floral Verde, Manga Bufante e', 'Vestido Feminino Midi com Fenda Estampa Floral Verde, Manga Bufante'),
 'vestido-midi-feminino-fenda-lateral-longo-tecido-p-m-g-moda': ('Vestido Mídi Feminino Fenda Lateral Longo Tecido P M G Moda Blogueira', 'Vestido Mídi Feminino Fenda Lateral Longo'),
 'blusa-feminina-estilosa-cropped-tricot-modal-texturizado-alc': ('Blusa Feminina Estilosa Cropped Tricot Modal Texturizado Alça DAIANA Sem', 'Blusa Feminina Estilosa Cropped Tricot Modal Texturizado Alça Daiana'),
 'calca-jogger-street-feminina-ampla-bolsos-funcionais-cintura': ('Calça Jogger Street Feminina Ampla Bolsos Funcionais Cintura e Bainha com', 'Calça Jogger Street Feminina Ampla Bolsos Funcionais Cintura e Bainha'),
 'saida-de-praia-calca-pantalona-de-tule': ('Saida de praia calça pantalona de tule', 'Saída de Praia Calça Pantalona de Tule'),
 'calca-pantalona-feminina-fendas-laterais-cintura-alto-forrad': ('Calça Pantalona Feminina Fendas Laterais Cintura Alto Forrado Moda Super', 'Calça Pantalona Feminina Fendas Laterais Cintura Alta Forrada'),
 'vestido-3-marias-liso-longo-com-botoes-forrados-e-cinto-com': ('Vestido 3 Marias Liso Longo Com Botões Forrados e Cinto com Detalhe em', 'Vestido 3 Marias Liso Longo com Botões Forrados e Cinto'),
 'conjunto-calca-e-blusa-feminina-calca-pantalona-com-blusa-fe': ('Conjunto Calça e Blusa Feminina Calça Pantalona Com Blusa Feminina Manga', 'Conjunto Calça Pantalona e Blusa Feminina'),
 'conjunto-blusa-regata-e-short-com-bolso-feminino-cos-cintura': ('Conjunto Blusa Regata e Short com Bolso Feminino Cós Cintura Alta com', 'Conjunto Blusa Regata e Short com Bolso Feminino Cós Cintura Alta'),
 'saia-curta-feminina-acetinada-alfaiataria-com-ziper-traseiro': ('Saia Curta Feminina Acetinada Alfaiataria Com Zíper Traseiro Moda Festa', 'Saia Curta Feminina Acetinada Alfaiataria com Zíper Traseiro'),
 'short-saia-alfaiataria-cintura-alta-elegante-com-fivela-moda': ('Short Saia Alfaiataria Cintura Alta Elegante Com Fivela Moda Blogueira', 'Short Saia Alfaiataria Cintura Alta Elegante com Fivela'),
 'saia-feminina-premium-midi-regata-com-fenda-feminino-luxo-pa': ('Saia Feminina Premium Midi Regata Com Fenda Feminino Luxo Para Festas', 'Saia Feminina Premium Midi Regata com Fenda Luxo para Festas'),
 'kit-bolsa-feminina-transversal-bolsa-tiracolo-anjik-carteira': ('Kit Bolsa Feminina Transversal Bolsa Tiracolo Anjik + Carteira Tendência', 'Kit Bolsa Feminina Transversal Tiracolo Anjik + Carteira Tendência'),
 'salto-bloco-sandalia-feminina-salto-grosso-quadrado-vermelho': ('Salto Bloco Sandália Feminina Salto Grosso Quadrado Vermelho Super', 'Salto Bloco Sandália Feminina Salto Grosso Quadrado Vermelho'),
 'sapatilha-feminino-mule-sapato-bico-fino-mocassim-rasteirinh': ('Sapatilha Feminino Mule Sapato Bico Fino Mocassim Rasteirinha Feminina', 'Sapatilha Feminina Mule Bico Fino Mocassim Rasteirinha'),
 'brinco-feminino-de-prata-925-lua-nova-banhado-a-prata-925-it': ('Brinco Feminino De Prata 925 Lua Nova Banhado a Prata 925 Italiana Brinco', 'Brinco Feminino de Prata 925 Lua Nova Banhado a Prata Italiana'),
 'colar-feminino-gargantilhas-chocker-cristais-de-vidro-colori': ('Colar feminino Gargantilhas chocker cristais de vidro colorido moda', 'Colar Feminino Gargantilha Choker Cristais de Vidro Coloridos'),
 'anel-feminino-de-letra-entre-e-escolha-a-sua-banho-a-ouro-24': ('Anel Feminino De Letra Entre e Escolha a Sua Banho a Ouro 24k Solitário', 'Anel Feminino de Letra Banho a Ouro 24k Solitário'),
 'kit-3-bolsa-feminina-sacola-shopper-transversal-de-ombro-peq': ('Kit 3 Bolsa Feminina Sacola Shopper Transversal De Ombro Pequena De Lado E', 'Kit 3 Bolsa Feminina Sacola Shopper Transversal de Ombro Pequena de Lado'),
 'kit-2-3-4-vestido-tubinho-feminino-canelado-alcinha-basico-v': ('Kit 2 3 4 Vestido Tubinho Feminino Canelado Alcinha Básico – Vestidinho', 'Kit 2 3 4 Vestido Tubinho Feminino Canelado Alcinha Básico'),
 'cropped-feminino-canelado-alca-fina-regata-feminina-new-york': ('Cropped Feminino Canelado Alça Fina Regata Feminina New York Blusinha', 'Cropped Feminino Canelado Alça Fina Regata New York'),
 'calca-cargo-feminina-preta-skinny-estilosa-moda-cinto-calca': ('Calça Cargo Feminina preta skinny estilosa moda cinto calça comprida', 'Calça Cargo Feminina Preta Skinny Estilosa com Cinto'),
 'calca-pantalona-feminina-wide-leg-moletinho-algodao-premium': ('Calça Pantalona Feminina Wide Leg Moletinho Algodão Premium Envio Rápido', 'Calça Pantalona Feminina Wide Leg Moletinho Algodão Premium'),
 'calca-tule-saia-de-praia-bolinha-saida-de-praia-saida-de-pra': ('Calça Tule Saia de Praia Bolinha Saída de Praia', 'Calça Tule Saia de Praia Bolinha'),
 'calca-de-moletom-grossa-sem-felpa-feminina-inverno-jogger-c': ('Calça de Moletom Grossa Sem Felpa Feminina Inverno Jogger c/ Bolsos Tecido', 'Calça de Moletom Grossa Sem Felpa Feminina Inverno Jogger com Bolsos'),
 'conjunto-2-pecas-short-cintura-alta-estampado-blusa-regata-c': ('Conjunto 2 peças Short Cintura Alta Estampado + Blusa Regata Casual Dia a', 'Conjunto 2 Peças Short Cintura Alta Estampado + Blusa Regata Casual'),
 'conjunto-feminino-blusa-regata-e-short-com-bolso-cintura-alt': ('Conjunto Feminino Blusa Regata e Short Com Bolso Cintura Alta Soltinho Não', 'Conjunto Feminino Blusa Regata e Short com Bolso Cintura Alta Soltinho'),
 'shorts-saia-couro-feminina-plissada-street-cintura-alta-cour': ('Shorts Saia Couro Feminina Plissada Street Cintura Alta Couro Cosplay', 'Shorts Saia Couro Feminina Plissada Street Cintura Alta'),
 'saia-longa-saida-de-praia-furada-com-fendas-e-cordao-de-regu': ('Saia longa Saída de praia furada com fendas e cordão de regulagem na', 'Saia Longa Saída de Praia Furada com Fendas e Cordão de Regulagem'),
 'saia-curta-tricot-furadinha-saida-de-praia-feminina-estilo-v': ('Saia CURTA Tricot Furadinha – Saída de Praia Feminina Estilo Verão / Mini', 'Saia Curta Tricot Furadinha Saída de Praia Feminina Estilo Verão'),
 'estilo-vintage-feminino-bolsa-de-mao-marrom-designer-versati': ('Estilo Vintage Feminino Bolsa de mão Marrom Designer Versátil Bolsa a', 'Estilo Vintage Feminino Bolsa de Mão Marrom Designer Versátil'),
 'bolsa-feminina-pequena-alca-transversal-tiracolo-lado-latera': ('Bolsa Feminina Pequena Alça Transversal Tiracolo Lado Lateral Mão Marca', 'Bolsa Feminina Pequena Alça Transversal Tiracolo'),
 'bolsa-feminina-media-bolsas-femininas-bolsa-pequena-feminina': ('Bolsa Feminina Media Bolsas Femininas Bolsa Pequena Feminina Bolsa Media', 'Bolsa Feminina Média Pequena'),
 'bolsas-femininas-bolsa-feminina-pequena-media-feminina-bolsa': ('Bolsas Femininas Bolsa Feminina Pequena Media Feminina Bolsa Transversal', 'Bolsa Feminina Pequena Média Transversal'),
 'bolsa-feminina-bolsas-femininas-bolsinha-media-feminina-bols': ('Bolsa feminina bolsas femininas bolsinha media feminina bolsa tiracolo', 'Bolsa Feminina Média Tiracolo'),
 'bolsa-feminina-bolsas-femininas-pequena-de-mao-tiracolo-bols': ('Bolsa Feminina Bolsas Femininas Pequena De Mão Tiracolo Bolsinha Bag', 'Bolsa Feminina Pequena de Mão Tiracolo'),
 'sapatilha-feminina-bico-fino-caramelo-elegante-sapato-femini': ('Sapatilha Feminina Bico Fino Caramelo Elegante Sapato Feminino Confortável', 'Sapatilha Feminina Bico Fino Caramelo Elegante Confortável'),
 'sapatilha-feminina-rasteirinha-sandalia-mocassim-feminino-ca': ('Sapatilha Feminina Rasteirinha Sandália Mocassim Feminino Casual Preta', 'Sapatilha Feminina Rasteirinha Sandália Mocassim Casual Preta'),
 'sapatilha-feminina-mocassim-feminino-rasteirinha-rasteira-ca': ('Sapatilha Feminina Mocassim Feminino Rasteirinha Rasteira Casual Bico Fino', 'Sapatilha Feminina Mocassim Rasteirinha Casual Bico Fino'),
 'sapatilha-bico-feminina-fino-casual-confortavel-sapato-bico': ('Sapatilha Bico Feminina Fino Casual Confortável Sapato bico ALONGADO D', 'Sapatilha Bico Feminina Fino Casual Confortável Sapato Bico Alongado'),
 'oculos-de-sol-london-gatinho-premium-vintage-classico-retro': ('Óculos de Sol London Gatinho Premium Vintage Clássico Retrô Blogueira', 'Óculos de Sol London Gatinho Premium Vintage Clássico Retrô'),
 'oculos-de-sol-capri-feminino-quadrado-grande-premium-classic': ('Óculos de Sol Capri Feminino Quadrado Grande Premium Clássico Blogueira', 'Óculos de Sol Capri Feminino Quadrado Grande Premium Clássico'),
 'oculos-de-sol-jade-gatinho-premium-vintage-classico-blogueir': ('Óculos de Sol Jade Gatinho Premium Vintage Clássico Blogueira Praia uv400', 'Óculos de Sol Jade Gatinho Premium Vintage Clássico Praia UV400'),
 'maxi-brinco-feminino-com-franja-e-micangas-sofisticacao-e-co': ('Maxi Brinco Feminino com Franja e Miçangas - Sofisticação e Cor para Um', 'Maxi Brinco Feminino com Franja e Miçangas'),
 'cinto-feminino-marrocos-boho-country-chic-disco-couro-vegano': ('Cinto Feminino Marrocos Boho Country Chic Disco - Couro Vegano Elegante e', 'Cinto Feminino Marrocos Boho Country Chic Disco Couro Vegano Elegante'),
 'choker-com-pingente-signos-de-prata-925-colar-feminino-40cm': ('Choker com Pingente Signos de Prata 925 Colar Feminino 40cm Banhado', 'Choker com Pingente Signos de Prata 925 Colar Feminino 40cm'),
}
for pid, (antigo, novo) in TITULOS.items():
    p = prods.get(pid)
    assert p is not None, f'id não encontrado: {pid}'
    assert p['nome'] == antigo, f"{pid}: esperado {antigo!r}, achei {p['nome']!r}"
    p['nome'] = novo

# --- verificações finais ---
assert len(d['produtos']) == 138
links = [p['link_afiliado'] for p in d['produtos']]
assert len(set(links)) == 138, 'links duplicados!'
assert all(l.startswith('https://s.shopee.com.br/') for l in links)
sem_av = [p['id'] for p in d['produtos'] if p.get('avaliacao') is None]
assert len(sem_av) == 5, sem_av
assert 'cores' not in prods['vestido-midi-metalizado-verao']
assert prods['brinco-ondulado-dourado']['preco'] == 17.99

out = json.dumps(d, ensure_ascii=False, indent=1)
if raw.endswith('\n'):
    out += '\n'
open(PATH, 'w', encoding='utf-8').write(out)
print(f'OK: {len(TITULOS)} títulos limpos; metalizado e brinco atualizados; loja renomeada.')
print('Sem avaliação (inalterados):', sem_av)

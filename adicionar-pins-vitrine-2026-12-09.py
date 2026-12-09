#!/usr/bin/env python3
"""Adiciona à vitrine Garimpos da Mi os produtos pinados no Pinterest (vynel365)
verificados no Portal em 2026-12-09. 11 produtos (14 aprovados - 1 já na vitrine
[short saia, ID 20299865003] - 1 sem foto em modelo [conjunto] - 1 variação preta
indisponível [saia midi babadinho]).

Comissão registrada = total do canal Shopee Vídeo (convenção dos 138 já cadastrados).
Preços = atuais do Portal 09/12/2026.
"""
import json, os
from PIL import Image

ROOT = os.path.dirname(os.path.abspath(__file__))
IMG_DIR = os.path.join(ROOT, "assets", "img")
DATA = os.path.join(ROOT, "data", "produtos.json")

# 1. Redimensiona as fotos novas para no máx. 800px (padrão da vitrine)
NEW_IMAGES = [
    "sapatilha-preta-bico-fino-encante.jpg",
    "camisa-social-branca-xinnix.jpg",
    "calca-jeans-wide-leg-preta-vocanos.jpg",
    "vestido-3-marias-azul-gozynf.jpg",
    "blusa-cropped-marrom-drapeada-typos.jpg",
    "vestido-longo-festa-ombro-esmeralda-iolanda.jpg",
    "colar-perolas-letra-lauret.jpg",
    "papete-azul-turquesa-strass-meijile.jpg",
    "camisa-social-branca-america-one.jpg",
    "vestido-midi-rodado-chocolate-imperio.jpg",
    "calca-pantalona-alfaiataria-preta-lineabrand.jpg",
]
for name in NEW_IMAGES:
    path = os.path.join(IMG_DIR, name)
    im = Image.open(path).convert("RGB")
    if max(im.size) > 800:
        im.thumbnail((800, 800), Image.LANCZOS)
        im.save(path, "JPEG", quality=82, optimize=True)
    else:
        im.save(path, "JPEG", quality=82, optimize=True)
    print(f"foto ok: {name} {im.size} {os.path.getsize(path)//1024}KB")

CDN = "https://down-br.img.susercontent.com/file/"

def prod(pid, nome, categoria, marca, preco, preco_anterior, avaliacao, vendas,
         comissao, link, imagem_cdn, imagem_local, descricao, ocasiao, foto_modelo=True):
    return {
        "id": pid, "nome": nome, "categoria": categoria, "marca": marca,
        "preco": preco, "preco_anterior": preco_anterior,
        "avaliacao": avaliacao, "vendas": vendas, "comissao": comissao,
        "link_afiliado": link, "imagem": CDN + imagem_cdn,
        "imagem_local": "assets/img/" + imagem_local,
        "descricao": descricao, "destaque": False, "visivel": True,
        "ocasiao": ocasiao, "foto_modelo": foto_modelo,
    }

NOVOS = [
    prod("sapatilha-preta-bico-fino-encante",
         "Sapatilha Feminina Preta Bico Fino Cruzado Confortável",
         "calcados", "Encante Store", 34.74, None, 4.8, "566 vendas", 14.5,
         "https://s.shopee.com.br/W8pkKQ6qc",
         "br-11134207-7r98o-mcykfirvk64he5", "sapatilha-preta-bico-fino-encante.jpg",
         "Sapatilha feminina preta de bico fino com detalhe cruzado, confortável para o trabalho e o dia a dia.",
         "trabalho"),
    prod("camisa-social-branca-xinnix",
         "Camisa Social Feminina Branca Manga Longa Elegante",
         "blusas", "XIN&NIX", 42.72, None, 4.9, "20 mil+ vendas", 13.5,
         "https://s.shopee.com.br/3VmRJg5sAC",
         "br-11134207-820m7-mt5ei8xx76yu5f", "camisa-social-branca-xinnix.jpg",
         "Camisa social feminina branca de manga longa com botões e colarinho, elegante para o trabalho.",
         "trabalho"),
    prod("calca-jeans-wide-leg-preta-vocanos",
         "Calça Jeans Feminina Wide Leg Preta",
         "calcas", "Vocanos", 49.90, None, 4.7, "40 mil+ vendas", 13.5,
         "https://s.shopee.com.br/4qHotwA2li",
         "br-11134207-81z1k-meehg61kyayq24", "calca-jeans-wide-leg-preta-vocanos.jpg",
         "Calça jeans feminina wide leg preta de alto padrão; o anúncio informa leves defeitos.",
         "dia a dia"),
    prod("vestido-3-marias-azul-gozynf",
         "Vestido 3 Marias Azul com Cinto e Botões",
         "vestidos", "GOZYNF STORE", 71.64, None, 4.8, "1 mil+ vendas", 30.5,
         "https://s.shopee.com.br/6VQ2sciGGK",
         "br-11134207-7r98o-m0cf2ovg9zdp46", "vestido-3-marias-azul-gozynf.jpg",
         "Vestido 3 marias azul com cinto e botões na frente, casual e elegante.",
         "dia a dia"),
    prod("blusa-cropped-marrom-drapeada-typos",
         "Blusa Regata Cropped Marrom Drapeada",
         "blusas", "Typos", 23.90, None, 4.9, "2 mil+ vendas", 14.5,
         "https://s.shopee.com.br/5Aue1mjmKu",
         "br-11134207-820m7-mspv02kr8kcneb", "blusa-cropped-marrom-drapeada-typos.jpg",
         "Blusa cropped marrom com drapeado frontal e alça fina, em suplex premium sem transparência.",
         "dia a dia"),
    prod("vestido-longo-festa-ombro-esmeralda-iolanda",
         "Vestido Longo de Festa Um Ombro Verde Esmeralda",
         "vestidos", "Iolanda Modas", 68.15, None, 4.7, "891 vendas", 32.5,
         "https://s.shopee.com.br/1qeC4KnxV2",
         "br-11134207-7r98o-lxmurpwfjcl22c", "vestido-longo-festa-ombro-esmeralda-iolanda.jpg",
         "Vestido longo de festa de um ombro só, verde esmeralda, modelo AnaBella.",
         "festa/sair"),
    prod("colar-perolas-letra-lauret",
         "Colar Feminino com Pérolas e Letra Inicial",
         "acessorios", "lauret joias", 24.90, 39.99, 4.9, "10 mil+ vendas", 14.5,
         "https://s.shopee.com.br/AAJJf07jUe",
         "br-11134207-820m1-mno9bgzaonpd50", "colar-perolas-letra-lauret.jpg",
         "Colar delicado com letra inicial e pérolas, banhado a ouro 18K, personalizado.",
         "festa/sair"),
    prod("papete-azul-turquesa-strass-meijile",
         "Papete Feminina Azul Turquesa com Strass",
         "calcados", "MEIJILE Loja de vendas", 39.90, 85.00, 4.9, "886 vendas", 13.5,
         "https://s.shopee.com.br/2qWivOGTFJ",
         "br-11134207-7r98o-m8de0br0z66p9c", "papete-azul-turquesa-strass-meijile.jpg",
         "Papete rasteira feminina azul turquesa com strass, confortável para o dia a dia.",
         "praia/verão", foto_modelo=False),
    prod("camisa-social-branca-america-one",
         "Camisa Social Feminina Branca Premium Alfaiataria",
         "blusas", "América one oficial", 29.80, 59.60, 4.9, "10 mil+ vendas", 14.5,
         "https://s.shopee.com.br/9V3crUv4SL",
         "br-11134207-820lx-mtqyuykfzbi8d3", "camisa-social-branca-america-one.jpg",
         "Camisa social feminina branca de manga longa em alfaiataria premium, elegante.",
         "trabalho"),
    prod("vestido-midi-rodado-chocolate-imperio",
         "Vestido Midi Rodado Chocolate com Botões",
         "vestidos", "Imperio Moda Oficial", 55.00, 119.99, 4.9, "10 mil+ vendas", 11.5,
         "https://s.shopee.com.br/30q97QrukG",
         "br-11134207-81ztc-mjssnlzv2ux282", "vestido-midi-rodado-chocolate-imperio.jpg",
         "Vestido midi rodado chocolate em malha canelada, com detalhes de botão e manga bufante.",
         "dia a dia"),
    prod("calca-pantalona-alfaiataria-preta-lineabrand",
         "Calça Pantalona Alfaiataria Preta Cintura Alta",
         "calcas", "LINEABRAND", 37.89, None, 4.7, "10 mil+ vendas", 13.5,
         "https://s.shopee.com.br/2BH27kcnAR",
         "br-11134207-820l9-mqyzghl27d3b41", "calca-pantalona-alfaiataria-preta-lineabrand.jpg",
         "Calça pantalona alfaiataria preta de cintura alta com cinto, zíper lateral e bolsos.",
         "trabalho"),
]

with open(DATA, encoding="utf-8") as f:
    data = json.load(f)

exist_ids = {p["id"] for p in data["produtos"]}
exist_links = {p["link_afiliado"] for p in data["produtos"]}
for p in NOVOS:
    assert p["id"] not in exist_ids, f"id duplicado: {p['id']}"
    assert p["link_afiliado"] not in exist_links, f"link duplicado: {p['link_afiliado']}"
    assert os.path.exists(os.path.join(ROOT, p["imagem_local"])), f"foto local ausente: {p['imagem_local']}"
    assert p["avaliacao"] >= 4.5 and p["comissao"] >= 10, f"fora dos critérios: {p['id']}"

data["produtos"].extend(NOVOS)
with open(DATA, "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

print(f"total na vitrine: {len(data['produtos'])} (era 138, +{len(NOVOS)})")
print("adicionados:", ", ".join(p["id"] for p in NOVOS))

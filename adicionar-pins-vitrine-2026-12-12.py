#!/usr/bin/env python3
"""Adiciona à vitrine Garimpos da Mi produtos dos Pins (vynel365) verificados
no Portal em 2026-12-12.

7 aprovados, mas só 3 entraram: as URLs de foto de 17, 18 e 25 vieram
quebradas da verificação (404 no CDN) e a do 10 não foi capturada; sem foto
real confirmada, ficam retidos (10 vestido festa vermelho, 17 vestido midi
tricot preto, 18 conjunto crochê praia, 25 calça jeans wide leg).

Fotos conferidas visualmente: kit (URL do Portal), xadrez (mesmo ID Shopee
22991821547 em página pública) e saia cetim (título+loja+avaliação exatos).

Comissão registrada = total do canal Shopee Vídeo (convenção da vitrine).
Preços = atuais do Portal 12/12/2026 (menor da faixa quando há variação).
"""
import json, os, shutil
from PIL import Image

ROOT = os.path.dirname(os.path.abspath(__file__))
IMG_DIR = os.path.join(ROOT, "assets", "img")
DATA = os.path.join(ROOT, "data", "produtos.json")
TMP = "/tmp/vitrine-1212"

# 1. Fotos novas: copia do download e redimensiona p/ no máx. 800px (padrão)
NEW_IMAGES = {
    "kit-5-saidas-de-praia-sultana.jpg": "kit-5-saidas-de-praia-sultana.raw",
    "vestido-xadrez-gola-alta-pitaya-vibes.jpg": "vestido-xadrez-tarta-pitaya-vibes.raw",
    "saia-midi-cetim-preta-blufashion.jpg": "saia-midi-cetim-preta-blufashion.raw",
}
for dest, src in NEW_IMAGES.items():
    path = os.path.join(IMG_DIR, dest)
    im = Image.open(os.path.join(TMP, src)).convert("RGB")
    if max(im.size) > 800:
        im.thumbnail((800, 800), Image.LANCZOS)
    im.save(path, "JPEG", quality=82, optimize=True)
    print(f"foto ok: {dest} {im.size} {os.path.getsize(path)//1024}KB")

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
    prod("kit-5-saidas-de-praia-sultana",
         "Kit 5 Saídas de Praia Pareô de Amarrar",
         "saias", "Sultana Fashion", 39.99, None, 4.7, "1 mil+ vendas", 33.5,
         "https://s.shopee.com.br/5qARaFJA6N",
         "sg-11134201-22100-ce081p9p7oiv02", "kit-5-saidas-de-praia-sultana.jpg",
         "Kit com 5 saídas de praia de amarrar em cores variadas, tamanho único que veste do 38 ao 42.",
         "praia/verão"),
    prod("vestido-xadrez-gola-alta-pitaya-vibes",
         "Vestido Curto Xadrez Gola Alta Manga Longa",
         "vestidos", "Pitaya Vibes", 31.90, None, 4.7, "2 mil+ vendas", 15.5,
         "https://s.shopee.com.br/9pgaR6XNSP",
         "br-11134207-7qukw-ljehcey8ty28cc", "vestido-xadrez-gola-alta-pitaya-vibes.jpg",
         "Vestido curto xadrez de gola alta e manga longa em malha canelada, tamanhos P ao EXG em várias cores.",
         "dia a dia"),
    prod("saia-midi-cetim-preta-blufashion",
         "Saia Midi de Cetim Preta Cintura Alta",
         "saias", "blufashion_oficial", 39.90, None, 4.8, "2 mil+ vendas", 11.5,
         "https://s.shopee.com.br/2VtzhG8F2n",
         "br-11134207-820m9-mqrsa1b0og7476", "saia-midi-cetim-preta-blufashion.jpg",
         "Saia midi de cetim acetinado que não marca, cintura alta, tamanhos P ao G1 nas cores preto, vinho, caramelo e azul marinho.",
         "festa/sair"),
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

antes = len(data["produtos"])
data["produtos"].extend(NOVOS)
with open(DATA, "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

print(f"total na vitrine: {len(data['produtos'])} (era {antes}, +{len(NOVOS)})")
print("adicionados:", ", ".join(p["id"] for p in NOVOS))

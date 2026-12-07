#!/usr/bin/env python3
"""Edições de texto em index.html, produto.html, assets/js/app.js,
assets/css/style.css, admin.html, sitemap.xml e robots.txt.
Cada substituição é verificada (contagem exata) — falha em voz alta
se o trecho esperado não for encontrado."""
import sys

def rep(path, old, new, count=1):
    s = open(path, encoding='utf-8').read()
    n = s.count(old)
    assert n == count, f'{path}: esperado {count}x, achei {n}x: {old[:90]!r}'
    open(path, 'w', encoding='utf-8').write(s.replace(old, new))
    print(f'OK {path}: {old[:60]!r}...')

# ================= index.html =================
rep('index.html',
    '<title>Acharia — Achadinhos escolhidos a dedo, para você | Moda feminina na Shopee</title>',
    '<title>Garimpos da Mi — Achadinhos escolhidos a dedo, para você | Moda feminina na Shopee</title>')
rep('index.html',
    '<meta name="description" content="Acharia: curadoria de moda feminina na Shopee',
    '<meta name="description" content="Garimpos da Mi: curadoria de moda feminina na Shopee')
rep('index.html',
    '<meta property="og:title" content="Acharia — Achadinhos escolhidos a dedo, para você">',
    '<meta property="og:title" content="Garimpos da Mi — Achadinhos escolhidos a dedo, para você">')
rep('index.html',
    'https://vynel-shop.vercel.app/assets/img/hero-poster.jpg',
    'https://garimpos-da-mi.vercel.app/assets/img/hero-poster.jpg')
rep('index.html',
    '<link rel="canonical" href="https://vynel-shop.vercel.app/">',
    '<link rel="canonical" href="https://garimpos-da-mi.vercel.app/">')
rep('index.html', '"name": "Acharia",', '"name": "Garimpos da Mi",')
rep('index.html',
    '<a class="logo" href="index.html">ACHARIA<small>achadinhos escolhidos a dedo</small></a>',
    '<a class="logo" href="index.html">GARIMPOS DA MI<small>achadinhos escolhidos a dedo</small></a>')
rep('index.html',
    'alt="Modelo com vestido midi creme em parede clara — coleção Acharia"',
    'alt="Modelo com vestido midi creme em parede clara — coleção Garimpos da Mi"')
rep('index.html', 'Tendências Outono', 'Tendências Verão')
rep('index.html', '<h3>Acharia.</h3>', '<h3>Garimpos da Mi.</h3>')
rep('index.html',
    'Aviso de afiliado: a Acharia é uma vitrine de curadoria',
    'Aviso de afiliado: a Garimpos da Mi é uma vitrine de curadoria')
rep('index.html',
    '© 2026 Acharia — Todos os direitos reservados.',
    '© 2026 Garimpos da Mi — Todos os direitos reservados.')

# Círculo Calças: foto de modelo de legging vinho (a foto do produto
# pantalona era uma vitrine com texto "PANTALONA" por cima).
rep('index.html',
    """      const ICONE_CATEGORIA = {
        conjuntos: 'assets/img/categoria-conjuntos.jpg',""",
    """      const ICONE_CATEGORIA = {
        // Calças: foto de modelo de legging vinho — a foto do produto
        // pantalona era uma vitrine com o texto "PANTALONA" por cima.
        calcas: 'assets/img/calca-legging-canelada-vinho-modelo.jpg',
        conjuntos: 'assets/img/categoria-conjuntos.jpg',""")

# Destaques x Novidades: Novidades exclui por construção os ids de Destaques.
rep('index.html',
    """      renderDestaques('novidades');
      ligarCarrossel('carrossel-destaques', 'car-prev', 'car-next');""",
    """      renderDestaques('novidades');
      ligarCarrossel('carrossel-destaques', 'car-prev', 'car-next');

      // Novidades NUNCA repetem os Destaques: por construção, são as 8
      // mais recentes EXCLUINDO os ids que já estão nos Destaques
      // (modo padrão 'novidades'). As duas seções não mostram mais
      // os mesmos 8 produtos.
      const idsDestaquesPadrao = new Set(listaDestaques('novidades').map(p => p.id));
      function listaNovidades() {
        return ordenarVitrine([...visiveis].reverse().filter(p => !idsDestaquesPadrao.has(p.id)).slice(0, 8));
      }""")
rep('index.html',
    """      // Novidades: linha horizontal com as 8 mais recentes, na ordem da vitrine
      renderGrid(document.getElementById('grid-novidades'), ordenarVitrine([...visiveis].reverse().slice(0, 8)), { compact: true });""",
    """      // Novidades: linha horizontal com as 8 mais recentes que NÃO estão
      // nos Destaques, na ordem da vitrine
      renderGrid(document.getElementById('grid-novidades'), listaNovidades(), { compact: true });""")
rep('index.html',
    "      function idsNovidades() { return ordenarVitrine([...visiveis].reverse().slice(0, 8)).map(p => p.id); }",
    "      function idsNovidades() { return listaNovidades().map(p => p.id); }")

# ================= produto.html =================
rep('produto.html', '<title>Produto — Acharia</title>', '<title>Produto — Garimpos da Mi</title>')
rep('produto.html',
    '<meta name="description" content="Veja o produto na Acharia e compre com segurança na Shopee.">',
    '<meta name="description" content="Veja o produto na Garimpos da Mi e compre com segurança na Shopee.">')
rep('produto.html',
    '<a class="logo" href="index.html">ACHARIA<small>achadinhos escolhidos a dedo</small></a>',
    '<a class="logo" href="index.html">GARIMPOS DA MI<small>achadinhos escolhidos a dedo</small></a>')
rep('produto.html',
    'Aviso de afiliado: a Acharia participa do Programa de Afiliados Shopee.',
    'Aviso de afiliado: a Garimpos da Mi participa do Programa de Afiliados Shopee.')
rep('produto.html',
    '© 2026 Acharia — Todos os direitos reservados.',
    '© 2026 Garimpos da Mi — Todos os direitos reservados.')
rep('produto.html',
    "document.title = 'Produto não encontrado — Acharia';",
    "document.title = 'Produto não encontrado — Garimpos da Mi';")
rep('produto.html',
    "document.title = p.nome + ' — Acharia';",
    "document.title = p.nome + ' — Garimpos da Mi';")
rep('produto.html',
    'A Acharia é uma vitrine de afiliados e pode receber uma comissão pela indicação',
    'A Garimpos da Mi é uma vitrine de afiliados e pode receber uma comissão pela indicação')
# Espaço em "R$ 25,90na Shopee": preço da página e barra fixa.
rep('produto.html',
    """<p class="price">${precoNum(p) != null ? BRL.format(precoNum(p)) : 'Ver preço na Shopee'}<small>na Shopee</small></p>""",
    """<p class="price">${precoNum(p) != null ? BRL.format(precoNum(p)) : 'Ver preço na Shopee'} <small>na Shopee</small></p>""")
rep('produto.html',
    """document.getElementById('sticky-preco').innerHTML = (precoNum(p) != null ? BRL.format(precoNum(p)) : 'Ver preço') + '<small>na Shopee</small>';""",
    """document.getElementById('sticky-preco').innerHTML = (precoNum(p) != null ? BRL.format(precoNum(p)) : 'Ver preço') + ' <small>na Shopee</small>';""")
# Botão WhatsApp na página do produto (após o CTA de compra).
rep('produto.html',
    """          <a class="btn btn-block" href="${escapeHtml(p.link_afiliado)}" target="_blank" rel="nofollow sponsored noopener" data-afiliado="${escapeHtml(p.id)}">Comprar na Shopee</a>""",
    """          <a class="btn btn-block" href="${escapeHtml(p.link_afiliado)}" target="_blank" rel="nofollow sponsored noopener" data-afiliado="${escapeHtml(p.id)}">Comprar na Shopee</a>
          <a class="btn btn-block btn-whats" href="https://wa.me/?text=${encodeURIComponent('Olha esse achadinho: ' + p.nome + ' por ' + (precoNum(p) != null ? BRL.format(precoNum(p)) : 'preço na Shopee') + ' — ' + p.link_afiliado)}" target="_blank" rel="noopener">Compartilhar no WhatsApp</a>""")

# ================= assets/js/app.js =================
rep('assets/js/app.js',
    '/* ACHARIA — lógica compartilhada: catálogo, cards, busca/filtros, looks, carrossel, cliques de afiliado */',
    '/* GARIMPOS DA MI — lógica compartilhada: catálogo, cards, busca/filtros, looks, carrossel, cliques de afiliado */')
# Espaço em "R$ 25,90na Shopee" no card.
rep('assets/js/app.js',
    """${preco != null ? `<span class="card-price">${BRL.format(preco)}<small>na Shopee</small></span>` : ''}""",
    """${preco != null ? `<span class="card-price">${BRL.format(preco)} <small>na Shopee</small></span>` : ''}""")
# Botão WhatsApp em cada card (após o CTA).
rep('assets/js/app.js',
    """  const preco = precoNum(p);
  const vendas = (opts.compact || !p.vendas) ? '' : `<span class="card-sales">${escapeHtml(p.vendas)}</span>`;""",
    """  const preco = precoNum(p);
  // Compartilhar no WhatsApp: mensagem com nome, preço e link de afiliado.
  const whats = (p.link_afiliado && /^https?:\\/\\//.test(p.link_afiliado))
    ? `<a class="btn${opts.compact ? ' btn-mini' : ''} btn-whats" href="https://wa.me/?text=${encodeURIComponent('Olha esse achadinho: ' + p.nome + ' por ' + (preco != null ? BRL.format(preco) : 'preço na Shopee') + ' — ' + p.link_afiliado)}" target="_blank" rel="noopener">${opts.compact ? 'WhatsApp' : 'Compartilhar no WhatsApp'}</a>`
    : '';
  const vendas = (opts.compact || !p.vendas) ? '' : `<span class="card-sales">${escapeHtml(p.vendas)}</span>`;""")
rep('assets/js/app.js',
    """      ${vendas}
      ${cta}
    </div>""",
    """      ${vendas}
      ${cta}
      ${whats}
    </div>""")

# Painel Perfil: rename + ranking "Mais clicados" (agrega 'acharia_cliques').
rep('assets/js/app.js',
    """function mostrarPerfil() {
  abrirPainel('Perfil', `
    <h3 class="painel-sub">Acharia.</h3>
    <p>Acharia é uma curadoria de achadinhos femininos na Shopee — para você se sentir linda sem pagar caro. Vestidos, blusas, calças, conjuntos, saias, bolsas, calçados e acessórios, todos com preço e avaliação verificados.</p>""",
    """/* Ranking de cliques em "Comprar na Shopee" (localStorage 'acharia_cliques',
   o mesmo registro do contador de cliques): agrega por produto, top 5. */
function rankingCliques() {
  let log = [];
  try { log = JSON.parse(localStorage.getItem('acharia_cliques') || '[]'); } catch (e) { log = []; }
  if (!Array.isArray(log)) return [];
  const cont = {};
  log.forEach(ev => { if (ev && ev.produto) cont[ev.produto] = (cont[ev.produto] || 0) + 1; });
  return Object.entries(cont).sort((a, b) => b[1] - a[1]).slice(0, 5);
}
function mostrarPerfil() {
  const top = rankingCliques();
  const maisClicados = top.length
    ? `<h3 class="painel-sub">Mais clicados</h3>
    <ol class="painel-lista">
      ${top.map(([id, n]) => {
        const p = ((CATALOGO && CATALOGO.produtos) || []).find(x => x.id === id);
        return `<li><a href="produto.html?id=${encodeURIComponent(id)}">${escapeHtml(p ? p.nome : id)}</a> — ${n} ${n === 1 ? 'clique' : 'cliques'}</li>`;
      }).join('')}
    </ol>`
    : '';
  abrirPainel('Perfil', `
    <h3 class="painel-sub">Garimpos da Mi.</h3>
    <p>Garimpos da Mi é uma curadoria de achadinhos femininos na Shopee — para você se sentir linda sem pagar caro. Vestidos, blusas, calças, conjuntos, saias, bolsas, calçados e acessórios, todos com preço e avaliação verificados.</p>""")
rep('assets/js/app.js',
    """    </ol>
    <h3 class="painel-sub">Aviso de afiliado</h3>
    <p>A Acharia é uma vitrine de curadoria e participa do Programa de Afiliados Shopee.""",
    """    </ol>
    ${maisClicados}
    <h3 class="painel-sub">Aviso de afiliado</h3>
    <p>A Garimpos da Mi é uma vitrine de curadoria e participa do Programa de Afiliados Shopee.""")

# ================= assets/css/style.css =================
rep('assets/css/style.css',
    """.btn-danger { background: var(--error); border-color: var(--error); }
.btn-danger:hover { background: #8f1b12; }""",
    """.btn-danger { background: var(--error); border-color: var(--error); }
.btn-danger:hover { background: #8f1b12; }
/* Compartilhar no WhatsApp: verde do app, branco por cima. */
.btn-whats { background: #25D366; border-color: #25D366; }
.btn-whats:hover, .btn-whats:active { background: #1da851; border-color: #1da851; }
/* Nos cards, o botão do WhatsApp ocupa a largura do card, abaixo do CTA. */
.card .btn-whats { display: flex; width: 100%; margin-top: 8px; min-height: 40px; padding: 10px 12px; font-size: 13px; }""")

# ================= admin.html (página visível: rename) =================
rep('admin.html', '<title>Admin — Acharia</title>', '<title>Admin — Garimpos da Mi</title>')
rep('admin.html',
    '<a class="logo" href="index.html">Acharia<span class="dot">.</span><small>achadinhos escolhidos a dedo</small></a>',
    '<a class="logo" href="index.html">Garimpos da Mi<span class="dot">.</span><small>achadinhos escolhidos a dedo</small></a>')
rep('admin.html', '<h1>Painel — Acharia</h1>', '<h1>Painel — Garimpos da Mi</h1>')

# ================= sitemap.xml + robots.txt (domínio novo da Vercel) =================
s = open('sitemap.xml', encoding='utf-8').read()
n = s.count('https://acharia.vercel.app/')
assert n == 26, f'sitemap: esperado 26, achei {n}'
open('sitemap.xml', 'w', encoding='utf-8').write(s.replace('https://acharia.vercel.app/', 'https://garimpos-da-mi.vercel.app/'))
print('OK sitemap.xml: 26 URLs para garimpos-da-mi.vercel.app')
rep('robots.txt',
    'Sitemap: https://acharia.vercel.app/sitemap.xml',
    'Sitemap: https://garimpos-da-mi.vercel.app/sitemap.xml')

print('TODAS AS EDIÇÕES APLICADAS')

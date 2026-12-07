/* GARIMPOS DA MI — lógica compartilhada: catálogo, cards, busca/filtros, looks, carrossel, cliques de afiliado */
const BRL = new Intl.NumberFormat('pt-BR', { style: 'currency', currency: 'BRL' });

const CATEGORIAS = {
  vestidos: 'Vestidos', blusas: 'Blusas', calcas: 'Calças', conjuntos: 'Conjuntos',
  saias: 'Saias', bolsas: 'Bolsas', calcados: 'Calçados', acessorios: 'Acessórios',
  'ate-50': 'Achadinhos até R$ 50'
};

const OCASIOES = {
  'dia a dia': 'Dia a dia', 'trabalho': 'Trabalho', 'festa/sair': 'Festa',
  'praia/verão': 'Praia', 'treino': 'Treino', 'reveillon': 'Réveillon'
};

let CATALOGO = null;
let CATALOGO_PROMESSA = null; // busca em andamento (evita requisições simultâneas)

async function carregarCatalogo() {
  if (CATALOGO) return CATALOGO;
  if (CATALOGO_PROMESSA) return CATALOGO_PROMESSA;
  CATALOGO_PROMESSA = (async () => {
  // Nunca usar catálogo salvo no navegador: versões antigas ficavam
  // desatualizadas e quebravam a grade. Sempre buscar o JSON do servidor.
  try {
    localStorage.removeItem('acharia_catalogo');
    localStorage.removeItem('vynel_catalogo');
  } catch (e) { /* armazenamento indisponível: segue normalmente */ }
  const normalizar = (d) => {
    if (Array.isArray(d)) return { produtos: d, categorias: [], looks: [] };
    if (d && Array.isArray(d.produtos)) return { produtos: d.produtos, categorias: d.categorias || [], looks: d.looks || [] };
    return null;
  };
  const esperar = (ms) => new Promise(r => setTimeout(r, ms));
  for (const url of ['data/produtos.json', '/produtos.json', '/data/produtos.json']) {
    // Retry: até 2 tentativas por URL antes de passar para a próxima.
    for (let tentativa = 1; tentativa <= 2; tentativa++) {
      try {
        const res = await fetch(url, { cache: 'no-store' });
        if (!res.ok) continue;
        const obj = normalizar(await res.json());
        if (obj && obj.produtos.length) { CATALOGO = obj; return CATALOGO; }
        break; // JSON inválido/vazio: não adianta repetir a mesma URL
      } catch (e) {
        if (tentativa < 2) await esperar(400); // tenta de novo antes de desistir
      }
    }
  }
  CATALOGO = { produtos: [], categorias: [], looks: [] };
  return CATALOGO;
  })();
  return CATALOGO_PROMESSA;
}

function imagemDoProduto(p) {
  return p.imagem_local || p.imagem || null;
}

function placeholderHTML(p) {
  const inicial = (p.nome || 'A').trim().charAt(0).toUpperCase();
  return `<div class="ph" role="img" aria-label="Imagem do produto ${escapeHtml(p.nome)} em breve"><span class="initial">${inicial}</span><span class="ph-label">Foto em breve</span></div>`;
}

function escapeHtml(s) {
  return String(s ?? '').replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
}

function estrelas(av) {
  const n = Number(av);
  if (av == null || !Number.isFinite(n)) return '';
  return `<span class="card-rating"><span class="star">★</span> <b>${n.toFixed(1).replace('.', ',')}</b> de 5</span>`;
}

/* Preço numérico válido ou null (nunca NaN): ordenação e filtros não
   podem assumir que o preço é número. */
function precoNum(p) {
  const n = Number(p && p.preco);
  return Number.isFinite(n) ? n : null;
}

function vendasNumero(p) {
  const m = String(p.vendas || '').match(/([\d.,]+)\s*(mil)?/i);
  if (!m) return 0;
  let n = parseFloat(m[1].replace(',', '.'));
  if (m[2]) n *= 1000;
  return isNaN(n) ? 0 : n;
}

/* Foto em modelo? Selo verificado visualmente no catálogo (foto_modelo).
   Produtos sem foto em modelo ficam por último nas vitrines que priorizam modelo. */
function temFotoModelo(p) { return p.foto_modelo === true; }
function comModeloPrimeiro(lista) {
  return [...lista].sort((a, b) => (temFotoModelo(b) ? 1 : 0) - (temFotoModelo(a) ? 1 : 0));
}

/* ---------- Ordenação da vitrine ----------
   1º) Mais bonitos no topo: foto em modelo, depois roupa antes de
       acessório, depois escore = avaliação × log10(vendas+10)
       (mais vendas e melhor avaliação na frente; poucas vendas
       não passam na frente só pela nota alta).
   2º) Dentro de cada par (2 produtos lado a lado), o mais barato fica à
       esquerda e o mais caro à direita — vale no grid de 2 colunas do
       celular e nas linhas do desktop (cada linha é formada por pares).
   Usada na linha "Acessórios" e na ordem padrão "Relevância" do
   catálogo; as ordenações manuais (menor/maior preço, avaliação)
   continuam como estão. */
/* Ordenação da vitrine: os MAIS BONITOS ficam no topo e, em cada par
   (cada linha é formada por pares), o mais caro fica à direita.
   "Bonito" = foto em modelo primeiro; depois ROUPA antes de acessório
   (vestido/blusa/calça em modelo vende o look; cinto e bolsa ficam
   para depois, mesmo com nota alta); depois um ESCORE que combina
   avaliação e vendas — avaliação × log10(vendas+10) — para que um
   produto com pouquíssimas vendas (ex.: 5 vendas e nota 5,0) NÃO
   passe na frente de um com muitas vendas e boa avaliação. Os de
   mais vendas e melhor avaliação ficam na frente. */
const ROUPAS = new Set(['vestidos', 'blusas', 'calcas', 'conjuntos', 'saias']);
function escoreVitrine(p) {
  const av = (typeof p.avaliacao === 'number' && Number.isFinite(p.avaliacao)) ? p.avaliacao : 0;
  return av * Math.log10(vendasNumero(p) + 10);
}
function ordenarVitrine(lista) {
  const bonitos = [...lista].sort((a, b) => {
    const modelo = (temFotoModelo(b) ? 1 : 0) - (temFotoModelo(a) ? 1 : 0);
    if (modelo) return modelo;
    const roupa = ((ROUPAS.has(b.categoria) ? 1 : 0) - (ROUPAS.has(a.categoria) ? 1 : 0));
    if (roupa) return roupa;
    return escoreVitrine(b) - escoreVitrine(a);
  });
  const ordenados = [];
  for (let i = 0; i < bonitos.length; i += 2) {
    ordenados.push(...bonitos.slice(i, i + 2).sort((a, b) => (precoNum(a) ?? Infinity) - (precoNum(b) ?? Infinity)));
  }
  return ordenados;
}

/* ---------- Variações de cores (estilo Zara) ----------
   Formato por produto (opcional): "cores": [{ nome, hex, imagem? }]
   Só preencher com cores VERIFICADAS na Shopee — nunca inventar.
   Produto sem "cores" não mostra nada. */
function coresDoProduto(p) {
  if (!p || !Array.isArray(p.cores)) return [];
  return p.cores.filter(c => c && typeof c.nome === 'string' && c.nome.trim() && typeof c.hex === 'string' && /^#[0-9A-Fa-f]{6}$/.test(c.hex.trim()));
}

/* Mini-bolinhas de cor no card (só visual). */
function coresMiniHTML(p) {
  const cores = coresDoProduto(p);
  if (!cores.length) return '';
  const dots = cores.map(c =>
    `<span class="cor-dot" style="background:${escapeHtml(c.hex)}" title="${escapeHtml(c.nome)}" aria-label="Cor ${escapeHtml(c.nome)}"></span>`).join('');
  return `<span class="cores-mini" aria-label="Disponível em ${cores.length} ${cores.length === 1 ? 'cor' : 'cores'}: ${escapeHtml(cores.map(c => c.nome).join(', '))}">${dots}<span class="cores-mini-nomes">${escapeHtml(cores.map(c => c.nome).join(' · '))}</span></span>`;
}

/* Bloco de cores da página do produto: swatches clicáveis + nome da cor selecionada.
   Só aparece quando há 2+ cores (com 1 cor só não há o que escolher).
   Cor ativa inicial, nesta ordem:
   1º) "cor_inicial" do produto (a cor da foto principal, registrada no JSON);
   2º) a cor cuja imagem é a foto principal (imagem_local);
   3º) NENHUMA marcada (nunca a primeira da lista por acaso) — a cliente
       escolhe e a foto só troca quando ela clicar numa cor. */
function coresHTML(p) {
  const cores = coresDoProduto(p);
  if (cores.length < 2) return '';
  const fotoPrincipal = imagemDoProduto(p);
  let idxInicial = -1;
  if (typeof p.cor_inicial === 'string' && p.cor_inicial.trim()) {
    idxInicial = cores.findIndex(c => c.nome === p.cor_inicial.trim());
  }
  if (idxInicial < 0) {
    idxInicial = cores.findIndex(c => c.imagem && fotoPrincipal && c.imagem === fotoPrincipal);
  }
  const rotulo = idxInicial >= 0 ? escapeHtml(cores[idxInicial].nome) : 'Escolha uma cor';
  const botoes = cores.map((c, i) =>
    `<button type="button" class="swatch${i === idxInicial ? ' ativo' : ''}" style="--cor:${escapeHtml(c.hex)}" data-imagem="${escapeHtml(c.imagem || '')}" data-nome="${escapeHtml(c.nome)}" role="radio" aria-checked="${i === idxInicial}" aria-label="Cor ${escapeHtml(c.nome)}" title="${escapeHtml(c.nome)}"></button>`).join('');
  return `<div class="cores" id="secao-cores">
    <p class="cores-label">Cor: <b id="cor-selecionada">${rotulo}</b></p>
    <div class="swatches" role="radiogroup" aria-label="Escolha a cor">${botoes}</div>
  </div>`;
}

/* Liga os cliques dos swatches na página do produto: atualiza a cor
   selecionada e, se a cor tiver imagem própria, troca a foto principal.
   Se a foto da variante falhar, volta para a foto original do produto
   (nunca fica sem foto nem com placeholder). */
function ligarCoresProduto(p) {
  const box = document.getElementById('secao-cores');
  if (!box) return;
  const nomeEl = document.getElementById('cor-selecionada');
  const botoes = [...box.querySelectorAll('.swatch')];
  botoes.forEach(btn => {
    btn.addEventListener('click', () => {
      botoes.forEach(b => { b.classList.remove('ativo'); b.setAttribute('aria-checked', 'false'); });
      btn.classList.add('ativo');
      btn.setAttribute('aria-checked', 'true');
      if (nomeEl) nomeEl.textContent = btn.dataset.nome || '';
      const novaImg = (btn.dataset.imagem || '').trim();
      if (!novaImg) return;
      const media = document.querySelector('.product-media');
      if (!media) return;
      const imgAtual = media.querySelector('img');
      if (imgAtual) {
        // Guarda a foto original para voltar a ela se a variante falhar.
        if (!imgAtual.dataset.srcOriginal) imgAtual.dataset.srcOriginal = imgAtual.src;
        imgAtual.dataset.corFallback = '1';
        imgAtual.src = novaImg;
        imgAtual.alt = p.nome + ' — cor ' + (btn.dataset.nome || '');
      } else {
        media.innerHTML = `<img src="${escapeHtml(novaImg)}" alt="${escapeHtml(p.nome)} — cor ${escapeHtml(btn.dataset.nome || '')}" data-fallback-nome="${escapeHtml(p.nome)}">`;
      }
    });
  });
}

function cardHTML(p, opts = {}) {
  const img = imagemDoProduto(p);
  const media = img
    ? `<img src="${escapeHtml(img)}" alt="${escapeHtml(p.nome)}" loading="lazy" data-fallback-nome="${escapeHtml(p.nome)}">`
    : placeholderHTML(p);
  const fav = ehFavorito(p.id);
  const favBtn = `<button type="button" class="fav-btn${fav ? ' ativo' : ''}" data-fav="${escapeHtml(p.id)}" aria-pressed="${fav}" aria-label="Favoritar ${escapeHtml(p.nome)}">♥</button>`;
  // CTA só com link de afiliado válido — sem href="null" nem botão morto.
  const cta = (p.link_afiliado && /^https?:\/\//.test(p.link_afiliado))
    ? (opts.compact
      ? `<a class="btn btn-mini" href="${escapeHtml(p.link_afiliado)}" target="_blank" rel="nofollow sponsored noopener" data-afiliado="${escapeHtml(p.id)}">Comprar na Shopee</a>`
      : `<a class="btn" href="${escapeHtml(p.link_afiliado)}" target="_blank" rel="nofollow sponsored noopener" data-afiliado="${escapeHtml(p.id)}">Comprar na Shopee</a>`)
    : '';
  const preco = precoNum(p);
  // Compartilhar no WhatsApp: mensagem com nome, preço e link de afiliado.
  const whats = (p.link_afiliado && /^https?:\/\//.test(p.link_afiliado))
    ? `<a class="btn${opts.compact ? ' btn-mini' : ''} btn-whats" href="https://wa.me/?text=${encodeURIComponent('Olha esse achadinho: ' + p.nome + ' por ' + (preco != null ? BRL.format(preco) : 'preço na Shopee') + ' — ' + p.link_afiliado)}" target="_blank" rel="noopener">${opts.compact ? 'WhatsApp' : 'Compartilhar no WhatsApp'}</a>`
    : '';
  const vendas = (opts.compact || !p.vendas) ? '' : `<span class="card-sales">${escapeHtml(p.vendas)}</span>`;
  return `<article class="card${opts.compact ? ' card-compact' : ''}">
    <div class="card-media">
      ${favBtn}
      ${media}
    </div>
    <div class="card-body">
      <span class="card-cat">${escapeHtml(CATEGORIAS[p.categoria] || p.categoria)}</span>
      <h3 class="card-title"><a href="produto.html?id=${encodeURIComponent(p.id)}">${escapeHtml(p.nome)}</a></h3>
      ${estrelas(p.avaliacao)}
      ${preco != null ? `<span class="card-price">${BRL.format(preco)} <small>na Shopee</small></span>` : ''}
      ${coresMiniHTML(p)}
      ${vendas}
      ${cta}
      ${whats}
    </div>
  </article>`;
}

function renderGrid(el, produtos, opts) {
  if (!el) return;
  // Nada de card vazio: só entram produtos com id, nome e link de afiliado.
  const validos = (produtos || []).filter(p => p && p.id && p.nome && p.link_afiliado);
  if (!validos.length) {
    el.innerHTML = '<p class="empty">Nenhum achadinho com esses filtros. Tente outra busca.</p>';
    return;
  }
  el.innerHTML = validos.map(p => cardHTML(p, opts)).join('');
}

function aplicarFiltros(produtos, { q = '', categoria = '', precoMax = null, ocasiao = '', ordenar = 'relevancia', colecao = null } = {}) {
  let lista = (produtos || []).filter(p => p && p.visivel !== false && p.id && p.nome);
  if (Array.isArray(colecao) && colecao.length) {
    const ids = new Set(colecao);
    lista = lista.filter(p => ids.has(p.id));
  }
  // Parâmetros inválidos são ignorados (nunca quebram a grade).
  if (categoria === 'ate-50') lista = lista.filter(p => (precoNum(p) ?? Infinity) <= 50);
  else if (categoria && CATEGORIAS[categoria]) lista = lista.filter(p => p.categoria === categoria);
  if (ocasiao && OCASIOES[ocasiao]) lista = lista.filter(p => (p.ocasiao || '') === ocasiao);
  if (precoMax != null && Number.isFinite(precoMax)) lista = lista.filter(p => (precoNum(p) ?? Infinity) <= precoMax);
  const termo = String(q || '').trim().toLowerCase();
  if (termo) {
    lista = lista.filter(p => {
      const alvo = [p.nome, p.descricao, p.marca, CATEGORIAS[p.categoria] || p.categoria, p.categoria, p.ocasiao]
        .filter(Boolean).join(' ').toLowerCase();
      return termo.split(/\s+/).every(palavra => alvo.includes(palavra));
    });
  }
  if (ordenar === 'menor-preco') lista = [...lista].sort((a, b) => (precoNum(a) ?? Infinity) - (precoNum(b) ?? Infinity));
  else if (ordenar === 'maior-preco') lista = [...lista].sort((a, b) => (precoNum(b) ?? -Infinity) - (precoNum(a) ?? -Infinity));
  else if (ordenar === 'avaliacao') lista = [...lista].sort((a, b) => (b.avaliacao ?? 0) - (a.avaliacao ?? 0));
  else lista = ordenarVitrine(lista); // Relevância (padrão): mais bonitos no topo, mais caros à direita do par
  return lista;
}

function renderLooks(el, cat) {
  if (!el || !cat.looks) return;
  el.innerHTML = cat.looks.map(look => {
    const pecas = (look.pecas || []).map(id => cat.produtos.find(p => p.id === id)).filter(Boolean);
    if (!pecas.length) return ''; // look sem peças válidas não quebra a página
    const total = pecas.reduce((s, p) => s + (precoNum(p) ?? 0), 0);
    return `<article class="look">
      <span class="look-ocasiao">${escapeHtml(OCASIOES[look.ocasiao] || look.ocasiao || 'Look')}</span>
      <h3>${escapeHtml(look.nome)}</h3>
      <p>${escapeHtml(look.descricao)}</p>
      <div class="look-pieces">
        ${pecas.map(p => {
          const img = imagemDoProduto(p);
          return `<div class="look-piece">
            ${img ? `<img src="${escapeHtml(img)}" alt="${escapeHtml(p.nome)}" loading="lazy" data-fallback-nome="${escapeHtml(p.nome)}">` : placeholderHTML(p)}
            <p>${escapeHtml(p.nome)}</p>
            ${precoNum(p) != null ? `<p class="lp-price">${BRL.format(precoNum(p))}</p>` : ''}
            <p><a href="produto.html?id=${encodeURIComponent(p.id)}">Ver peça →</a></p>
          </div>`;
        }).join('')}
      </div>
      <p class="look-total">Total do look: <b>${BRL.format(total)}</b></p>
      <a class="btn" href="produto.html?id=${encodeURIComponent(pecas[0].id)}">Ver o look completo</a>
    </article>`;
  }).join('');
}

/* Carrossel horizontal: setas rolam por um card; arraste nativo no mobile. */
function ligarCarrossel(carId, prevId, nextId) {
  const car = document.getElementById(carId);
  const prev = document.getElementById(prevId);
  const next = document.getElementById(nextId);
  if (!car || !prev || !next) return;
  const passo = () => (car.querySelector('.card')?.offsetWidth || 260) + 12;
  prev.addEventListener('click', () => car.scrollBy({ left: -passo(), behavior: 'smooth' }));
  next.addEventListener('click', () => car.scrollBy({ left: passo(), behavior: 'smooth' }));
}

/* Vídeo do hero: leve, mudo, sem autoplay com som; pausa em conexão lenta / economia de dados. */
function cuidarVideoHero() {
  const v = document.getElementById('hero-video');
  if (!v) return;
  const conn = navigator.connection || {};
  const lenta = conn.saveData || (conn.effectiveType && ['slow-2g', '2g', '3g'].includes(conn.effectiveType));
  if (lenta) { v.removeAttribute('autoplay'); v.pause(); return; }
  const io = new IntersectionObserver(entries => {
    entries.forEach(en => { if (en.isIntersecting) v.play().catch(() => {}); else v.pause(); });
  }, { threshold: 0.2 });
  io.observe(v);
}

// Se uma imagem falhar (ex.: URL remota fora do ar), mostra o placeholder elegante.
// Exceção: foto trocada por uma variante de cor — aí volta para a foto
// original do produto (data-src-original), nunca para o placeholder.
document.addEventListener('error', (e) => {
  const img = e.target;
  if (img.tagName === 'IMG' && img.dataset.fallbackNome) {
    if (img.dataset.corFallback && img.dataset.srcOriginal && img.src !== img.dataset.srcOriginal) {
      delete img.dataset.corFallback;
      img.src = img.dataset.srcOriginal;
      return;
    }
    const tmp = document.createElement('div');
    tmp.innerHTML = placeholderHTML({ nome: img.dataset.fallbackNome });
    img.replaceWith(tmp.firstChild);
  }
}, true);

// Registra cliques em links de afiliado (local; em produção, enviar para Supabase — ver schema.sql)
document.addEventListener('click', (e) => {
  const a = e.target.closest('a[data-afiliado]');
  if (!a) return;
  try {
    const log = JSON.parse(localStorage.getItem('acharia_cliques') || '[]');
    log.push({ produto: a.dataset.afiliado, data: new Date().toISOString(), destino: a.href });
    localStorage.setItem('acharia_cliques', JSON.stringify(log.slice(-500)));
  } catch (err) { /* armazenamento indisponível: o clique segue normalmente */ }
});

/* ---------- Favoritos (localStorage, só no navegador da visitante) ---------- */
function lerLista(chave) {
  try {
    const v = JSON.parse(localStorage.getItem(chave) || '[]');
    return Array.isArray(v) ? v : [];
  } catch (e) { return []; }
}
function salvarLista(chave, lista) {
  try { localStorage.setItem(chave, JSON.stringify(lista)); } catch (e) { /* sem armazenamento: segue */ }
}
function lerFavoritos() { return lerLista('acharia_favoritos'); }
function ehFavorito(id) { return lerFavoritos().includes(id); }
function alternarFavorito(id) {
  let fav = lerFavoritos();
  fav = fav.includes(id) ? fav.filter(x => x !== id) : [...fav, id];
  salvarLista('acharia_favoritos', fav);
  document.querySelectorAll('[data-fav]').forEach(b => {
    if (b.dataset.fav !== id) return;
    const on = fav.includes(id);
    b.classList.toggle('ativo', on);
    b.setAttribute('aria-pressed', String(on));
  });
  return fav;
}
/* Coração dos cards: favorita/desfavorita sem sair da página. */
document.addEventListener('click', (e) => {
  const fav = e.target.closest('[data-fav]');
  if (!fav) return;
  e.preventDefault();
  alternarFavorito(fav.dataset.fav);
  /* Se o painel de Favoritos estiver aberto, atualiza a lista na hora. */
  const corpo = document.getElementById('painel-corpo');
  const painelEl = document.getElementById('painel');
  if (corpo && painelEl && !painelEl.hidden && corpo.querySelector('#grid-favoritos')) mostrarFavoritos();
});

/* ---------- Painel (Favoritos / Perfil) ---------- */
/* Foco preso no modal: Tab circula só dentro do painel; Escape fecha. */
let ultimoFocoPainel = null;
function abrirPainel(titulo, html) {
  const painel = document.getElementById('painel');
  if (!painel) return false;
  ultimoFocoPainel = document.activeElement;
  document.getElementById('painel-titulo').textContent = titulo;
  document.getElementById('painel-corpo').innerHTML = html;
  painel.hidden = false;
  document.body.style.overflow = 'hidden';
  const fechar = painel.querySelector('.painel-fechar');
  if (fechar) fechar.focus();
  return true;
}
function fecharPainel() {
  const painel = document.getElementById('painel');
  if (!painel) return;
  painel.hidden = true;
  document.body.style.overflow = '';
  if (ultimoFocoPainel && ultimoFocoPainel.focus) ultimoFocoPainel.focus();
  ultimoFocoPainel = null;
}
document.addEventListener('keydown', (e) => {
  const painel = document.getElementById('painel');
  if (!painel || painel.hidden || e.key !== 'Tab') return;
  const focos = [...painel.querySelectorAll('button, a[href], input, select, [tabindex]:not([tabindex="-1"])')]
    .filter(el => !el.disabled && el.offsetParent !== null);
  if (!focos.length) return;
  const primeiro = focos[0];
  const ultimo = focos[focos.length - 1];
  if (e.shiftKey && document.activeElement === primeiro) { e.preventDefault(); ultimo.focus(); }
  else if (!e.shiftKey && document.activeElement === ultimo) { e.preventDefault(); primeiro.focus(); }
});
function produtosPorIds(ids) {
  const prods = (CATALOGO && CATALOGO.produtos) || [];
  return ids.map(id => prods.find(p => p.id === id)).filter(Boolean);
}
function mostrarFavoritos() {
  const favs = produtosPorIds(lerFavoritos());
  if (!favs.length) {
    abrirPainel('Favoritos', '<p class="empty">Você ainda não favoritou nada.<br>Toque no ♥ de um achadinho para guardá-lo aqui.</p>');
    return;
  }
  abrirPainel('Favoritos', '<div class="grid grid-compact" id="grid-favoritos"></div>');
  renderGrid(document.getElementById('grid-favoritos'), favs, { compact: true });
}
/* Ranking de cliques em "Comprar na Shopee" (localStorage 'acharia_cliques',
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
    <p>Garimpos da Mi é uma curadoria de achadinhos femininos na Shopee — para você se sentir linda sem pagar caro. Vestidos, blusas, calças, conjuntos, saias, bolsas, calçados e acessórios, todos com preço e avaliação verificados.</p>
    <h3 class="painel-sub">Como funciona</h3>
    <ol class="painel-lista">
      <li>Escolha sem erro — só entra aqui o que tem avaliação real e preço justo.</li>
      <li>Um clique e é seu — você vai direto para o produto na Shopee.</li>
      <li>Compre tranquila — pagamento e entrega pela Shopee, com total segurança.</li>
    </ol>
    ${maisClicados}
    <h3 class="painel-sub">Aviso de afiliado</h3>
    <p>A Garimpos da Mi é uma vitrine de curadoria e participa do Programa de Afiliados Shopee. Ao clicar em “Comprar na Shopee” e concluir uma compra, podemos receber uma comissão, sem custo adicional para você. Os preços e a disponibilidade são os da Shopee no momento da compra e podem mudar sem aviso.</p>`);
}
document.addEventListener('click', (e) => {
  if (e.target.closest('[data-fechar-painel]')) fecharPainel();
});
document.addEventListener('keydown', (e) => {
  if (e.key === 'Escape') fecharPainel();
});

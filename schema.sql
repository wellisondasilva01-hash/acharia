-- Acharia — schema Supabase (PostgreSQL)
-- Como usar: no painel do Supabase, SQL Editor > rodar este arquivo.
-- RLS: leitura pública apenas do que a vitrine precisa; escrita só para admins autenticados.

-- Extensão para IDs
create extension if not exists "pgcrypto";

-- Categorias
create table if not exists categorias (
  id uuid primary key default gen_random_uuid(),
  slug text unique not null,
  nome text not null,
  descricao text,
  ordem int default 0,
  ativa boolean default true,
  created_at timestamptz default now()
);

-- Produtos
create table if not exists produtos (
  id uuid primary key default gen_random_uuid(),
  slug text unique not null,
  nome text not null,
  descricao text,
  marca text,
  preco numeric(10,2) not null check (preco >= 0),
  preco_anterior numeric(10,2), -- opcional; só preencher se houver preço anterior real
  avaliacao numeric(2,1) check (avaliacao >= 0 and avaliacao <= 5),
  vendas_texto text,
  categoria_id uuid references categorias(id) on delete set null,
  destaque boolean default false,
  visivel boolean default true,
  created_at timestamptz default now(),
  updated_at timestamptz default now()
);

-- Imagens do produto (a primeira, ordem 0, é a capa)
create table if not exists imagens (
  id uuid primary key default gen_random_uuid(),
  produto_id uuid references produtos(id) on delete cascade,
  url text not null,
  alt text,
  ordem int default 0,
  created_at timestamptz default now()
);

-- Banners da home
create table if not exists banners (
  id uuid primary key default gen_random_uuid(),
  titulo text not null,
  subtitulo text,
  cta_texto text,
  cta_link text,
  ativo boolean default true,
  ordem int default 0,
  created_at timestamptz default now()
);

-- Configurações gerais da loja (textos, aviso de afiliado, etc.)
create table if not exists configuracoes (
  chave text primary key,
  valor text not null,
  updated_at timestamptz default now()
);

-- Usuários admin (espelha auth.users do Supabase Auth)
create table if not exists usuarios_admin (
  id uuid primary key references auth.users(id) on delete cascade,
  nome text,
  papel text default 'admin' check (papel in ('admin','editor')),
  created_at timestamptz default now()
);

-- Links de afiliado (um produto pode ter mais de um, ex.: Shopee + outra loja)
create table if not exists links_afiliados (
  id uuid primary key default gen_random_uuid(),
  produto_id uuid references produtos(id) on delete cascade,
  rede text not null default 'shopee',
  url text not null,
  comissao_percentual numeric(5,2),
  ativo boolean default true,
  created_at timestamptz default now()
);

-- Cliques nos botões "Ver na Shopee" (analytics próprio)
create table if not exists cliques (
  id uuid primary key default gen_random_uuid(),
  produto_id uuid references produtos(id) on delete set null,
  link_id uuid references links_afiliados(id) on delete set null,
  origem text, -- ex.: 'home', 'produto', 'categoria'
  user_agent text,
  created_at timestamptz default now()
);

-- Eventos genéricos (busca, filtro, visualização de produto)
create table if not exists eventos (
  id uuid primary key default gen_random_uuid(),
  tipo text not null, -- 'view_produto', 'busca', 'filtro_categoria'
  produto_id uuid references produtos(id) on delete set null,
  detalhe jsonb,
  created_at timestamptz default now()
);

-- Histórico de alterações (auditoria do admin)
create table if not exists historico (
  id uuid primary key default gen_random_uuid(),
  usuario_id uuid references auth.users(id) on delete set null,
  entidade text not null, -- 'produto', 'banner', 'categoria', 'configuracao'
  entidade_id uuid,
  acao text not null, -- 'criar', 'editar', 'excluir'
  antes jsonb,
  depois jsonb,
  created_at timestamptz default now()
);

-- Índices úteis
create index if not exists idx_produtos_categoria on produtos(categoria_id);
create index if not exists idx_produtos_visivel_destaque on produtos(visivel, destaque);
create index if not exists idx_cliques_produto_data on cliques(produto_id, created_at);
create index if not exists idx_eventos_tipo_data on eventos(tipo, created_at);

-- Row Level Security
alter table categorias enable row level security;
alter table produtos enable row level security;
alter table imagens enable row level security;
alter table banners enable row level security;
alter table configuracoes enable row level security;
alter table usuarios_admin enable row level security;
alter table links_afiliados enable row level security;
alter table cliques enable row level security;
alter table eventos enable row level security;
alter table historico enable row level security;

-- Leitura pública da vitrine
create policy "leitura publica categorias" on categorias for select using (ativa = true);
create policy "leitura publica produtos" on produtos for select using (visivel = true);
create policy "leitura publica imagens" on imagens for select using (true);
create policy "leitura publica banners" on banners for select using (ativo = true);
create policy "leitura publica configuracoes" on configuracoes for select using (true);
create policy "leitura publica links" on links_afiliados for select using (ativo = true);

-- Registro público de cliques e eventos (insert apenas)
create policy "insert publico cliques" on cliques for insert with check (true);
create policy "insert publico eventos" on eventos for insert with check (true);

-- Escrita restrita a admins autenticados (tabela usuarios_admin)
-- Obs.: em produção, crie as policies de insert/update/delete com:
--   using (exists (select 1 from usuarios_admin where id = auth.uid()))
-- Exemplo para produtos:
create policy "admin gerencia produtos" on produtos
  for all using (exists (select 1 from usuarios_admin where id = auth.uid()))
  with check (exists (select 1 from usuarios_admin where id = auth.uid()));

-- Dados iniciais: categorias da loja
insert into categorias (slug, nome, ordem) values
  ('vestidos','Vestidos',1), ('blusas','Blusas',2), ('calcas','Calças',3),
  ('conjuntos','Conjuntos',4), ('saias','Saias',5), ('bolsas','Bolsas',6),
  ('calcados','Calçados',7), ('acessorios','Acessórios',8)
on conflict (slug) do nothing;

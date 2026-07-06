-- Schema do banco de leads da página de vendas do FlowNC (Cloudflare D1).
-- Aplicar em produção:  wrangler d1 execute flownc_leads --file=site/functions/schema.sql --remote
-- Aplicar localmente:   wrangler d1 execute flownc_leads --file=site/functions/schema.sql --local
-- Espelha PLANO-PAINEL-ADMIN.md §3 para o painel futuro ler o mesmo banco.

CREATE TABLE IF NOT EXISTS leads (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  email TEXT NOT NULL UNIQUE,
  nome TEXT,                    -- opcional
  versao TEXT DEFAULT 'C',      -- página única no beta = 'C' fixo (teste A/B só pós-tráfego)
  origem TEXT,                  -- 'desktop' | 'mobile'
  criado_em TEXT NOT NULL DEFAULT (datetime('now')),
  status TEXT DEFAULT 'novo'
);

CREATE INDEX IF NOT EXISTS idx_leads_criado_em ON leads (criado_em);

-- Report de bugs do app desktop (contrato 02-CONTEXTO-FLOWNC.md §16 bloco I).
CREATE TABLE IF NOT EXISTS bug_reports (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  descricao TEXT NOT NULL,
  versao TEXT,
  maquina_ativa TEXT,
  tela TEXT,
  origem TEXT,                   -- 'desktop'
  criado_em TEXT NOT NULL,       -- ISO enviado pelo app (quando o reporte foi criado, nao recebido)
  recebido_em TEXT NOT NULL DEFAULT (datetime('now')),
  status TEXT DEFAULT 'novo'
);

CREATE INDEX IF NOT EXISTS idx_bug_reports_recebido_em ON bug_reports (recebido_em);

# Especificação Técnica de Licenciamento Offline — FlowNC

> **Documento:** `05-SPEC-TECNICA-LICENCIAMENTO-OFFLINE.md`  
> **Status:** Proposta de Arquitetura Aprovada  
> **Objetivo:** Estabelecer a arquitetura do motor de licenciamento offline-first do FlowNC, garantindo proteção contra pirataria sem violar a inegociável regra de funcionamento sem internet no chão de fábrica.

---

## 1. Premissas de Projeto (Offline-First)

1.  **Isolamento Industrial:** As ferramentarias e mold shops bloqueiam o acesso à internet em computadores da produção por segurança contra vírus que paralisam máquinas e para proteção intelectual de arquivos G-code. O FlowNC **nunca** deve depender de requisições HTTP obrigatórias durante a execução do linter ou do editor em lote.
2.  **Execução Portátil:** O software roda a partir de pendrives ou de diretórios de rede locais. A licença deve ser portátil de forma similar ao executável.

---

## 2. A Chave de Licença Criptográfica (`license.key`)

O sistema de ativação utiliza criptografia de chave pública/privada (algoritmo **Ed25519**). O par de chaves funciona da seguinte forma:
-   **Chave Privada:** Mantida em segurança no servidor de checkout/geração de licenças (servidor do FlowNC). Usada para assinar digitalmente os metadados de licença do usuário.
-   **Chave Pública:** Embutida de forma rígida (*hardcoded*) no código-fonte do FlowNC. Usada pelo app para verificar a validade do arquivo de licença.

### Estrutura do Arquivo JSON de Licença

O arquivo de licença, chamado `license.key`, é um JSON simples contendo os metadados e uma assinatura em formato hexadecimal:

```json
{
  "licenciado_para": "luciano.usinagem@gmail.com",
  "identificador": "123.456.789-00",
  "tipo_plano": "pessoal",
  "limite_lote": 9999,
  "expira_em": "2027-08-01T23:59:59Z",
  "data_geracao": "2026-08-01T12:00:00Z",
  "versao_format": 1,
  "assinatura": "b8a6e87fbcde31298457f9203da7e492211516e87493aef4c7832810cd04918ef9302bb41e9742ef..."
}
```

---

## 3. Fluxo de Validação Local no Motor Python

O componente do app responsável pelo controle da licença carrega o arquivo `license.key` no boot da aplicação (verificando no mesmo diretório do `.exe` ou na pasta padrão `%APPDATA%/FlowNC/`).

```mermaid
graph TD
    A[Abertura do App] --> B{Arquivo license.key existe?}
    B -- Não --> C[Ativa Modo Grátis <br/> Limite: 5 arquivos/lote]
    B -- Sim --> D[Lê metadados e Assinatura]
    D --> E{Assinatura Ed25519 é Válida com Chave Pública?}
    E -- Não --> F[Aviso: Licença Corrompida ou Inválida <br/> Ativa Modo Grátis]
    E -- Sim --> G{Data Atual do PC <= expira_em?}
    G -- Não --> H[Aviso: Licença Expirada <br/> Ativa Modo Grátis]
    G -- Sim --> I{Proteção Anti-Rollback Válida?}
    I -- Não --> J[Aviso: Relógio do Sistema Inconsistente <br/> Ativa Modo Grátis]
    I -- Sim --> K[Ativa Licença Completa <br/> Libera Lote Completo]
```

### Algoritmo de Validação (Exemplo Python no `core/`)

```python
import json
import datetime
from cryptography.hazmat.primitives.asymmetric import ed25519

PUBLIC_KEY_HEX = "85b951232a5241f79cdb0b56c7a690008b5d09d73bd04f18b5432e8264576634"

def verificar_licenca_local(path_licenca: str, path_meta_seguranca: str) -> dict:
    try:
        with open(path_licenca, 'r', encoding='utf-8') as f:
            dados = json.load(f)
        
        # 1. Separar dados da assinatura
        assinatura = bytes.fromhex(dados.pop("assinatura"))
        dados_ordenados = json.dumps(dados, sort_keys=True).encode('utf-8')
        
        # 2. Validar assinatura Ed25519
        public_key = ed25519.Ed25519PublicKey.from_public_bytes(bytes.fromhex(PUBLIC_KEY_HEX))
        public_key.verify(assinatura, dados_ordenados)
        
        # 3. Validar data de expiração
        data_expiracao = datetime.datetime.fromisoformat(dados["expira_em"].replace("Z", "+00:00"))
        if datetime.datetime.now(datetime.timezone.utc) > data_expiracao:
            return {"status": "expirada", "limite_lote": 5}
            
        # 4. Proteção Anti-Rollback (Verificação de relógio atrasado)
        data_ultima_execucao = obter_data_seguranca(path_meta_seguranca)
        data_atual_pc = datetime.datetime.now()
        if data_atual_pc < data_ultima_execucao:
            return {"status": "rollback_detectado", "limite_lote": 5}
            
        # Grava a nova data atual como última execução
        atualizar_data_seguranca(path_meta_seguranca, data_atual_pc)
        
        return {"status": "valida", "limite_lote": dados["limite_lote"], "licenciado": dados["licenciado_para"]}
        
    except Exception:
        return {"status": "invalida", "limite_lote": 5}
```

---

## 4. Proteção Anti-Rollback (Controle do Relógio do PC)

Como ferramentarias podem tentar atrasar o relógio do Windows para burlar a data `expira_em`, o FlowNC implementa um mecanismo silencioso:
1.  O arquivo binário `%APPDATA%/FlowNC/flownc_meta.dat` registra, de forma ofuscada (XOR simples), a data e hora da última vez que o app foi fechado com sucesso.
2.  No próximo boot, se o relógio do sistema indicar uma data anterior ao registro desse arquivo, o app identifica a alteração intencional de relógio e ativa o modo grátis preventivamente, solicitando contato com o suporte para reajustar.
3.  **Tolerância a reinicialização abrupta:** A checagem tem tolerância de 1 hora de atraso para evitar falsos positivos decorrentes de oscilações normais de fuso horário da placa-mãe.

---

## 5. Interface com a UI do Usuário (Mockup)

-   Se o arquivo `license.key` for inválido ou ausente e a fila de lote exceder 5 arquivos, o app exibirá um modal visual no painel. O design de ativação de licença deve conter:
    1.  Botão *"Carregar arquivo license.key"* que abre um seletor de arquivos local do Windows.
    2.  Instrução limpa: *"Seu arquivo de licença pessoal ou corporativo é gerado no checkout de assinatura e enviado por e-mail. Basta salvá-lo no pendrive ou pasta do programa."*

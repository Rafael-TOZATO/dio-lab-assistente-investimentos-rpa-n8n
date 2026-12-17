# Agensi Listing — Finance Workflow Skill

## Skill Name
Finance Workflow Skill — RPA, n8n & Gemini

## Summary
Automatiza ingestão de dados financeiros demonstrativos com Python, valida payloads JSON e integra workflows n8n com Gemini para gerar mensagens informativas, sem executar transações ou recomendar investimentos.

## What it does
- Extrai registros de páginas HTML autorizadas ou fixtures locais.
- Normaliza saldos e valida campos essenciais.
- Gera payload JSON versionado para processamento automatizado.
- Envia os dados ao webhook n8n com timeout, retry limitado e chave de idempotência.
- Aciona Gemini pelo workflow n8n para compor mensagens informativas.
- Permite simulação offline e testes automatizados sem serviços externos.

## Who it's for
1. **Desenvolvedores Python/RPA:** automatizam ingestão e tratamento de dados. Exemplo: "Extraia a tabela HTML autorizada e monte o payload normalizado sem enviá-lo."
2. **Consultores n8n:** conectam fontes de dados a fluxos de atendimento. Exemplo: "Prepare o workflow de webhook e valide o JSON recebido."
3. **Equipes de operações financeiras:** padronizam mensagens informativas com registros de demonstração ou dados autorizados. Exemplo: "Processe os registros fictícios e gere mensagens explicativas por perfil."
4. **Criadores de agentes e automações:** incorporam uma etapa de ingestão de dados a um agente existente. Exemplo: "Revise a configuração desta Skill e produza um plano de implantação no meu n8n."

## Full Description
### Visão geral
Finance Workflow Skill é um pacote de automação para ler dados tabulares autorizados, normalizá-los em Python, validar o contrato JSON e transmiti-los a um webhook n8n. O workflow pode chamar Gemini para produzir mensagens explicativas em português.

### Arquitetura
HTML autorizado → Python/BeautifulSoup → validação e normalização → JSON schema versionado → HTTP POST → n8n → Gemini → resposta agregada.

### Segurança e limites
A Skill não acessa contas bancárias, não movimenta recursos, não emite ordens, não oferece aconselhamento financeiro individual e não promete rentabilidade. A fixture do pacote contém somente dados fictícios. Dados reais exigem autorização, finalidade definida, base legal, minimização e controles de privacidade. O comprador deve validar os textos do modelo antes de utilizá-los com clientes.

### Execução
A Skill pode ser testada offline sem n8n ou Gemini. A integração externa requer uma instância n8n do comprador, credencial Gemini configurada na instância e URL de webhook de produção. O workflow exportado permanece desativado por padrão para evitar ativação acidental.

## Technical details
Python 3.10+, Requests, BeautifulSoup e pytest. CLI em `scripts/run_pipeline.py`; lógica em `scripts/pipeline.py`; testes offline em `tests/`; workflow importável em `n8n/workflow-n8n.json`; instruções em `SKILL.md` e `AGENTS.md`. Instalação: `pip install -r requirements.txt`. Simulação: `python scripts/run_pipeline.py --input-html docs/index.html --dry-run`. Integração: configurar `N8N_WEBHOOK_URL`, importar workflow, configurar credencial Gemini e ativar manualmente o webhook. O modelo padrão indicado é Gemini 4 Hydrogen, sujeito à disponibilidade e compatibilidade do nó Gemini instalado na instância do comprador.

## See it in action
### The request
"Use os dados fictícios em docs/index.html. Extraia os dez registros, valide e normalize os saldos, gere o payload JSON e execute em modo dry-run. Explique como ligar o webhook n8n e quais verificações devem ocorrer antes do envio real."

### The result
**Resumo:** a execução local identificou dez registros fictícios na tabela HTML. Os campos nome, e-mail, saldo e perfil foram validados; os saldos em formato brasileiro foram convertidos para valores decimais com duas casas. O payload foi criado com `schema_version=1.0`, origem identificada, modo `demo` e uma lista `customers`. Como a solicitação foi executada em `--dry-run`, nenhuma requisição HTTP foi enviada e nenhum serviço externo foi acessado.

| Verificação | Resultado esperado |
|---|---|
| Registros lidos | 10 registros fictícios |
| Campos obrigatórios | Nome, e-mail, saldo e perfil |
| Normalização monetária | Decimal com duas casas |
| Schema | `1.0` |
| Modo de execução | `demo` |
| Requisição externa | Não realizada |
| Idempotência | Chave determinística preparada no modo de envio |

**Exemplo de payload:**

```json
{
  "schema_version": "1.0",
  "source": "docs/index.html",
  "mode": "demo",
  "customers": [
    {
      "id": "<stable-demo-id>",
      "nome": "Ana Silva",
      "email": "ana@example.invalid",
      "saldo_brl": "12500.00",
      "perfil": "conservador"
    }
  ]
}
```

**Próximos passos para integração real:** importar `n8n/workflow-n8n.json`; configurar credencial Gemini diretamente no n8n; revisar o modelo e o prompt; ativar manualmente o workflow; definir `N8N_WEBHOOK_URL`; executar o CLI sem `--dry-run`; monitorar status HTTP e execução do n8n. Testes automatizados usam mocks e não substituem um teste de conectividade com a instância do comprador. Mensagens de IA são informativas e não constituem recomendação de investimento.

## Compatibility Note
Distribuído no formato aberto `SKILL.md` com frontmatter YAML e instruções Markdown. Pode ser adaptado por ambientes com carregadores compatíveis, incluindo Claude Code, Cursor, Codex CLI, Gemini CLI e VS Code Copilot. A descoberta e as permissões dependem de cada plataforma. Não declara integração MCP nativa nem certificação oficial dessas ferramentas.

## Pricing Model
**One-time** recomendado para esta versão inicial. O comprador recebe a Skill, o CLI, o workflow exportado e documentação. Custos recorrentes de n8n, hospedagem, API Gemini e infraestrutura são contratados e pagos diretamente pelo comprador. Não há serviço gerenciado ou suporte contínuo incluído neste pacote.

## Tags, Categories & Usecases
- **Categories:** Automation, AI Agents, Finance Operations, Developer Tools.
- **Tags:** Python, RPA, n8n, Google Gemini, Webhook, JSON, Data Processing, Agent Skill.
- **Use cases:** ingestão de tabelas HTML, normalização de dados, integração webhook, mensagens informativas com IA, automação de processos demonstrativos.

## Permissions
### Requires
- Python 3.10+ para execução do CLI.
- Instância n8n para integração externa.

### Optional
- Conta Google com acesso à API/modelo Gemini, configurada no n8n.
- Fonte HTML autorizada pelo comprador.

### Note for buyers
A Skill não exige API key para simulação local. A integração real depende da sua instância n8n e da credencial Gemini configurada por você. Use somente dados autorizados; não é ferramenta de recomendação financeira ou execução de transações.

### Tools Used
- Terminal / Shell: obrigatório para executar CLI e testes.
- Read Files: obrigatório para ler HTML e configurações.
- Write Files: usado para gerar/configurar arquivos locais.
- Browser: opcional para revisar fonte autorizada.
- Network Access: necessário somente para buscar fonte externa e enviar ao webhook.
- Environment Variables: necessário para URL do webhook e fonte externa.

### Needs access to
- n8n: necessário para execução do workflow externo.
- Google Gemini API: opcional, necessário para geração de mensagens pela IA.

### File Scopes
- `SKILL.md`
- `AGENTS.md`
- `README.md`
- `scripts/**/*.py`
- `tests/**/*.py`
- `n8n/*.json`
- `docs/**/*.html`
- `docs/**/*.md`
- `assets/*`
- `.env.example`
- `requirements.txt`

## FAQ
**Preciso de API key para testar?** Não. O modo dry-run e a suíte de testes funcionam localmente sem Gemini ou n8n.

**A Skill recomenda investimentos?** Não. Produz somente mensagens informativas com ressalvas explícitas; não analisa suitability nem recomenda produtos financeiros.

**Como conecto ao meu n8n?** Importe o JSON, configure Gemini no cofre de credenciais, ative o workflow e informe a URL de produção no `N8N_WEBHOOK_URL`.

**O workflow já vem ativo?** Não. Ele é importado desativado por segurança e deve ser revisado e ativado pelo administrador da instância.

**Os dados de demonstração são reais?** Não. O pacote inclui apenas registros fictícios para testes. Substitua a fonte por dados próprios e autorizados antes de qualquer uso operacional.

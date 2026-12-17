<p align="center">
  <img src="./cover_840x560.gif" width="100%" alt="Finance Workflow Skill — Python, Webhook, n8n e Gemini">
</p>

<h1 align="center">Finance Workflow Skill — Automação de Atendimento Financeiro Demonstrativo</h1>

<p align="center">
  Transforme registros financeiros demonstrativos em payloads estruturados, valide os dados com Python e encaminhe-os a workflows n8n com suporte a Gemini. Execução local simulável, integração HTTP controlada e limites claros de segurança.
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python 3.10+">
  <img src="https://img.shields.io/badge/n8n-Workflow-EA4B71?style=for-the-badge&logo=n8n&logoColor=white" alt="n8n Workflow">
  <img src="https://img.shields.io/badge/Google%20Gemini-Generative%20AI-4285F4?style=for-the-badge&logo=googlegemini&logoColor=white" alt="Google Gemini">
  <img src="https://img.shields.io/badge/RPA-Data%20Ingestion-0F766E?style=for-the-badge" alt="RPA Data Ingestion">
  <br>
  <img src="https://img.shields.io/badge/REST-Webhook-2563EB?style=for-the-badge" alt="REST Webhook">
  <img src="https://img.shields.io/badge/Agensi.io-Agent%20Skill-6366F1?style=for-the-badge" alt="Agensi.io Agent Skill">
  <img src="https://img.shields.io/badge/SKILL.md-Portable-334155?style=for-the-badge" alt="SKILL.md Portable">
  <img src="https://img.shields.io/badge/Quality%20Gates-Local%20Tests-16A34A?style=for-the-badge" alt="Quality Gates Local Tests">
</p>

## O que a ferramenta faz

- Extrai linhas de uma tabela HTML autorizada ou fixture local.
- Normaliza saldos em formato decimal e valida campos obrigatórios.
- Gera payload JSON versionado para processamento downstream.
- Envia payload por HTTP POST com timeout, retry limitado e chave de idempotência.
- Integra com workflow n8n que pode usar Gemini para produzir mensagens informativas.
- Permite simulação offline com `--dry-run` e testes automatizados com mocks.

## Arquitetura

`HTML autorizado → Python RPA → validação/normalização → JSON → REST Webhook → n8n → Gemini → resposta`

## Limites e segurança

Esta ferramenta não acessa contas bancárias, não executa transações, não compra ou vende ativos e não oferece recomendação de investimento. Os dados em `docs/index.html` são fictícios e servem apenas como fixture. Não utilize dados pessoais ou financeiros reais sem base legal, autorização, minimização e controles adequados. O prompt do agente proíbe inventar produtos, taxas, rentabilidades ou garantias.

A licença MIT deste repositório cobre somente os materiais originais licenciados pelo mantenedor. Consulte `docs/THIRD_PARTY_AND_PROVENANCE.md` antes de redistribuir ou substituir fontes de dados.

## Instalação rápida

Requer **Python 3.10+**.

```bash
git clone [https://github.com/Rafael-TOZATO/dio-lab-assistente-investimentos-rpa-n8n.git](https://github.com/Rafael-TOZATO/dio-lab-assistente-investimentos-rpa-n8n.git)
cd dio-lab-assistente-investimentos-rpa-n8n
python -m venv .venv
# Windows: .venv\Scripts\activate
# Linux/macOS: source .venv/bin/activate
python -m pip install -r requirements.txt
```

## Simulação offline

```bash
python scripts/run_pipeline.py --input-html docs/index.html --dry-run
python -m unittest discover -s tests -v
```

> O modo `--dry-run` apenas gera e imprime o JSON. Não chama rede nem webhook.

## Configuração da integração n8n

1. Importe `n8n/workflow-n8n.json` na sua instância.
2. Configure a credencial Google Gemini diretamente no cofre de credenciais do n8n.
3. Confira a disponibilidade do modelo selecionado na sua conta e ajuste-o se necessário.
4. Ative o workflow manualmente e copie a URL de produção do nó Webhook.
5. Configure `N8N_WEBHOOK_URL` no ambiente local. Consulte `.env.example`.
6. Execute `python scripts/run_pipeline.py` para transmitir o payload.

## Exemplo de solicitação

> Leia os registros fictícios de `docs/index.html`, valide os campos, normalize os saldos, monte o JSON e simule o processamento sem enviar requisições externas.

## Estrutura

```text
SKILL.md
AGENTS.md
scripts/pipeline.py
scripts/run_pipeline.py
tests/test_pipeline.py
n8n/workflow-n8n.json
docs/index.html
docs/data.csv
docs/DEMO.md
docs/THIRD_PARTY_AND_PROVENANCE.md
assets/
requirements.txt
.env.example
LICENSE
```

## Compatibilidade de Agent Skill

A skill usa o formato aberto `SKILL.md` com frontmatter YAML e instruções em Markdown. Pode ser adaptada a ambientes que leem esse padrão, incluindo **Claude Code**, **Cursor**, **Codex CLI**, **Gemini CLI**, **VS Code Copilot** e outros agentes. A compatibilidade efetiva depende do carregador de skills e das permissões configuradas em cada ambiente; não implica integração MCP nativa.

## 📬 CONTATOS E PERFIS

| Categoria | Plataforma | Link |
| :--- | :--- | :--- |
| 💻 **Projects & Portfolios** | App Ecosystem / Dev Hub | https://tozato-ai-core.vercel.app |
| 💻 **Projects & Portfolios** | Rafael Tozato \| Hub Profissional | https://rafael-tozato-hub.vercel.app |
| 🧩 **Agensi.io** | Creator | https://www.agensi.io/creators/rafael-ornelas-tozato |
| 🐙 **Codes & Repositories** | GitHub | https://github.com/Rafael-TOZATO |
| ✍️ **Articles & Publications** | Medium | https://medium.com/@ornelas.tozato |
| ✍️ **Articles & Publications** | DEV Community | https://dev.to/rafaeltozato |
| 🪟 **Microsoft Learn** | Perfil | https://learn.microsoft.com/pt-br/users/rafaelornelastozato-2209 |
| 💼 **LinkedIn** | Perfil Profissional | https://www.linkedin.com/in/rafaeltozato81 |
| 📬 **Contact** | E-mail | ornelas.tozato@gmail.com |

## Licença

MIT para os arquivos originais cobertos por esta licença. Direitos de terceiros permanecem com seus respectivos titulares.

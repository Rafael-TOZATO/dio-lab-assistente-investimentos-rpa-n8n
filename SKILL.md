---
name: assistente-investimentos-rpa-n8n
description: Orquestra ingestão e tratamento de dados financeiros demonstrativos, valida payloads e aciona workflows n8n com Gemini para gerar mensagens informativas, sem executar transações nem recomendar investimentos.
---

# Assistente de Automação Financeira com RPA e n8n

## Propósito e escopo
Coordena a extração de registros de uma fonte autorizada, normalização de dados, validação de payload e envio a webhook n8n. O workflow pode encaminhar cada registro a um modelo Gemini para gerar uma explicação informativa baseada exclusivamente em dados e regras fornecidas pelo operador.

Esta skill é uma automação técnica demonstrativa. Não é consultoria financeira, recomendação individual de investimento, corretora ou sistema de execução de ordens. Não invente taxas, produtos, rentabilidades, garantias ou adequação ao investidor.

## Pré-requisitos
- Python 3.10+ e instalação via `python -m pip install -r requirements.txt`.
- Instância n8n gerenciada pelo comprador, com workflow importado e ativado.
- URL do webhook no ambiente `N8N_WEBHOOK_URL`.
- Credencial Google Gemini cadastrada diretamente no n8n, quando usar o nó de IA.
- Fonte HTML sob autorização do operador. A fixture em `docs/index.html` contém apenas dados fictícios.

## Variáveis de ambiente
Copie `.env.example` para configuração local protegida. Para fonte externa, defina `SOURCE_URL` com uma URL que você possua ou esteja autorizado a processar; a fixture sintética local pode ser usada sem fonte externa. Defina `N8N_WEBHOOK_URL` somente para envio real. Credenciais Gemini ficam no cofre de credenciais do n8n, nunca no arquivo de ambiente do repositório.

## Fluxo operacional
1. Confirmar que a fonte e os dados estão autorizados e são fictícios ou devidamente anonimizados.
2. Executar extração e normalização: `python scripts/run_pipeline.py --input-html docs/index.html --dry-run`.
3. Conferir o JSON, o número de registros e os campos antes do envio.
4. Importar `n8n/workflow-n8n.json` na instância do comprador.
5. Configurar credencial Gemini na interface de credenciais n8n; confirmar modelo disponível na conta.
6. Ativar o workflow e copiar URL de produção do webhook.
7. Definir `N8N_WEBHOOK_URL` e executar `python scripts/run_pipeline.py`.
8. Verificar resposta HTTP, execução no n8n e saída do nó Respond to Webhook.

## Quality Gates obrigatórios
- Schema: `schema_version=1.0`, lista `customers` não vazia e campos normalizados.
- Segurança: nenhuma chave, token, e-mail ou dado pessoal real em commits, logs ou exemplos públicos.
- HTTP: timeout configurado, retry exponencial somente para falhas transitórias e resposta não-2xx tratada como erro.
- Idempotência: cada payload gera chave determinística `Idempotency-Key`; o workflow deve manter tratamento idempotente no destino.
- Dados: não processar dados reais de clientes sem base legal, autorização, minimização e controles de privacidade.
- IA: saída deve declarar limites e nunca apresentar sugestão como aconselhamento financeiro personalizado.

## Entregáveis
Payload JSON normalizado, status de envio, quantidade de registros processados, mensagens informativas retornadas pelo workflow e registro de validação.

## Limitações
A integração real exige configuração de URL, credenciais e ativação na instância n8n do comprador. Testes locais usam mocks e não comprovam conexão com uma instância externa.

# Demonstração

## Solicitação

"Leia os registros fictícios disponíveis em docs/index.html, valide os saldos e perfis, gere um payload JSON e simule o envio sem chamar serviços externos."

## Resultado esperado

A execução local identifica 10 registros fictícios, converte os saldos brasileiros em valores decimais normalizados e gera um JSON com `schema_version=1.0`, `source`, `mode=demo` e a lista `customers`. A opção `--dry-run` imprime o payload e termina sem iniciar requisições HTTP. O teste unitário cobre a extração HTML, validação de campos, normalização de moeda, schema e envio HTTP simulado com mock.

Nenhuma instância n8n ou conta Google é necessária para este teste. A integração real requer importar e ativar o workflow na instância do comprador, configurar a credencial Gemini e fornecer a URL de produção do webhook. As mensagens produzidas pelo modelo são informativas, baseadas em dados demonstrativos, e não representam aconselhamento ou recomendação individual de investimento.

<p align="center">
  <img src="./cover_840x560.gif" alt="Assistente de Investimentos com RPA e IA Generativa" title="Assistente de Investimentos com RPA e IA Generativa" width="100%">
</p>

<h1 align="center">Assistente de Investimentos com RPA e IA Generativa</h1>

<p align="center">
  <a href="https://www.python.org/">
    <img src="https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python 3.10+">
  </a>
  <a href="https://n8n.io/">
    <img src="https://img.shields.io/badge/n8n-RPA%20%26%20Orquestra%C3%A7%C3%A3o-EA4B71?style=for-the-badge&logo=n8n&logoColor=white" alt="n8n RPA e Orquestração">
  </a>
  <a href="https://ai.google.dev/">
    <img src="https://img.shields.io/badge/Gemini-IA%20Generativa-8E75B2?style=for-the-badge&logo=googlegemini&logoColor=white" alt="Gemini IA Generativa">
  </a>
  <a href="https://jupyter.org/">
    <img src="https://img.shields.io/badge/Jupyter-Notebook-F37626?style=for-the-badge&logo=jupyter&logoColor=white" alt="Jupyter Notebook">
  </a>
  <a href="https://codeql.github.com/">
    <img src="https://img.shields.io/badge/CodeQL-Security-0F80C1?style=for-the-badge&logo=github&logoColor=white" alt="CodeQL Security">
  </a>
  <a href="https://opensource.org/licenses/MIT">
    <img src="https://img.shields.io/badge/Licen%C3%A7a-MIT-yellow?style=for-the-badge&logo=opensourceinitiative&logoColor=white" alt="Licença MIT">
  </a>
</p>

## Sobre o Projeto

Este projeto educacional demonstra como combinar **RPA em Python**, **orquestração de workflows no n8n** e **IA generativa** em um cenário de atendimento relacionado ao mercado financeiro.

O notebook extrai dados de uma página de demonstração, organiza informações de clientes — como nome, saldo e perfil de investidor — e prevê o envio desses dados a um webhook do n8n. O workflow processa cada cliente e usa um agente de IA para gerar uma mensagem informativa e personalizada de acordo com o perfil e o saldo.

O projeto não executa transações nem acessa contas financeiras. As mensagens geradas são demonstrativas e não constituem recomendação de investimento.

> **Estado atual da integração:** o notebook ainda contém um TODO para enviar os dados ao webhook, e o workflow exportado está inativo. Para executar o pipeline de ponta a ponta, configure o webhook e as credenciais no n8n e ative o workflow.

## Fluxo de Funcionamento (Pipeline de Dados)

1. **Extração de dados — Web Scraping/RPA**  
   O notebook usa `requests` e `BeautifulSoup` para buscar e interpretar a tabela de clientes da [página de demonstração da DIO](https://digitalinnovationone.github.io/dio-lab-assistente-investimentos-rpa-n8n/).

2. **Processamento e tratamento**  
   Cada linha da tabela é convertida em um dicionário Python com os campos `nome`, `email`, `saldo` e `perfil`. O notebook atual não usa Pandas; a transformação é feita com estruturas nativas do Python.

3. **Orquestração no n8n**  
   O arquivo `n8n/workflow.json` define um webhook POST chamado `clientes`, seguido pelo nó **Split Out**, que separa os dados em itens individuais. O notebook ainda precisa ser conectado ao webhook para enviar a lista de clientes.

4. **IA Generativa**  
   O agente de IA recebe o perfil e o saldo do cliente. O workflow atual está configurado para usar **Google Gemini 1.5 Flash** e inclui opções ilustrativas de investimento no prompt. **OpenAI GPT-4 não está conectado no workflow atual**; pode ser considerado como alternativa mediante configuração de um nó e de credenciais apropriadas.

5. **Resultado Final**  
   Quando o workflow estiver ativo e configurado, o nó **Responder Webhook** devolve o texto gerado pelo agente. A resposta pode então ser apresentada ou utilizada pelo sistema que chamou o webhook.

## Tecno-Stack e Ferramentas

- **Python 3.10+:** linguagem recomendada para executar o notebook.
- **Requests e BeautifulSoup:** dependências usadas atualmente para buscar e interpretar o HTML.
- **Pandas:** não é usado no notebook atual; pode ser adicionado se o processamento tabular evoluir.
- **Jupyter Notebook:** ambiente para executar `rpa/extrair_clientes.ipynb`.
- **n8n:** workflow exportado em `n8n/workflow.json`; requer importação, configuração das credenciais e ativação.
- **Google Gemini 1.5 Flash:** modelo configurado no workflow atual.
- **OpenAI GPT-4:** alternativa possível, ainda não configurada neste repositório.
- **Qualidade e Governança 4.0:** referências a ISO 9001 e Lean Six Sigma Green Belt relacionadas a práticas de qualidade e melhoria contínua; os selos não representam certificação deste projeto.
- **CodeQL:** selo informativo sobre a ferramenta. Não há workflow CodeQL configurado no repositório.
- **Licença MIT:** selo incluído conforme solicitado. O repositório ainda não contém um arquivo `LICENSE`; adicione-o na raiz para formalizar a licença.

## Como Executar o Projeto Localmente

Requer Python 3.10 ou superior. O repositório ainda não possui `requirements.txt`, então as dependências são instaladas diretamente com `pip`.

1. Clone o repositório e entre na pasta do projeto:

   ```bash
   git clone [https://github.com/Rafael-TOZATO/dio-lab-assistente-investimentos-rpa-n8n.git](https://github.com/Rafael-TOZATO/dio-lab-assistente-investimentos-rpa-n8n.git)
   cd dio-lab-assistente-investimentos-rpa-n8n

<p align="center">
  <a href="https://rafael-tozato-hub.vercel.app/"><img src="https://img.shields.io/badge/Hub_Profissional-Acessar-BFDBFE?style=flat-square&logo=vercel&logoColor=1E3A8A&labelColor=EFF6FF" alt="Hub Profissional"></a>
  <a href="https://tozato-ai-core.vercel.app/"><img src="https://img.shields.io/badge/Tozato_AI_Core-Acessar-BFDBFE?style=flat-square&logo=vercel&logoColor=1E3A8A&labelColor=EFF6FF" alt="Tozato AI Core"></a>
  <a href="Curr%C3%ADculo_Executivo_Rafael_Ornelas_Tozato.pdf"><img src="https://img.shields.io/badge/Curr%C3%ADculo_Executivo-PDF-BBF7D0?style=flat-square&logo=adobeacrobatreader&logoColor=14532D&labelColor=F0FDF4" alt="Currículo Executivo"></a>
  <a href="https://www.linkedin.com/in/rafaeltozato81"><img src="https://img.shields.io/badge/LinkedIn-Perfil-BAE6FD?style=flat-square&logo=linkedin&logoColor=0C4A6E&labelColor=F0F9FF" alt="LinkedIn"></a>
  <a href="https://github.com/Rafael-TOZATO"><img src="https://img.shields.io/badge/GitHub-Reposit%C3%B3rios-CBD5E1?style=flat-square&logo=github&logoColor=0F172A&labelColor=F8FAFC" alt="GitHub"></a>
  <br>
  <a href="https://www.agensi.io/creators/rafael-ornelas-tozato"><img src="https://img.shields.io/badge/Agensi.io-Creator-BFDBFE?style=flat-square&logoColor=1E3A8A&labelColor=EFF6FF" alt="Agensi.io"></a>
  <a href="https://medium.com/@ornelas.tozato"><img src="https://img.shields.io/badge/Medium-Artigos-E9D5FF?style=flat-square&logo=medium&logoColor=581C87&labelColor=FAF5FF" alt="Medium"></a>
  <a href="https://dev.to/rafaeltozato"><img src="https://img.shields.io/badge/DEV-Community-E2E8F0?style=flat-square&logo=devdotto&logoColor=1E293B&labelColor=F8FAFC" alt="DEV Community"></a>
  <a href="https://learn.microsoft.com/pt-br/users/rafaelornelastozato-2209"><img src="https://img.shields.io/badge/Microsoft_Learn-Transcript-E0F2FE?style=flat-square&logo=microsoft&logoColor=0369A1&labelColor=F0F9FF" alt="Microsoft Learn"></a>
  <a href="mailto:ornelas.tozato@gmail.com"><img src="https://img.shields.io/badge/E--mail-Contato-FECDD3?style=flat-square&logo=gmail&logoColor=881337&labelColor=FFF1F2" alt="E-mail"></a>
</p>

# Quem escreveu este servidor?

O servidor da aula é **customizado, escrito por nós**. O SDK oficial implementa MCP; nossas funções definem dados e comportamento. Há servidores oficiais de fornecedores e um ecossistema fortemente comunitário. Não há um censo nesta aula que sustente uma porcentagem global. Nome conhecido, logo ou a palavra “official” não comprovam autoria.

## Fontes para começar uma avaliação

| Fonte | O que verificar |
|---|---|
| [GitHub MCP](https://github.com/github/github-mcp-server) | Organização `github`, links do fornecedor, versão e escopos; avaliar modo somente leitura |
| [Stripe MCP](https://docs.stripe.com/mcp) | Endpoint indicado pela documentação do próprio fornecedor e permissões da conta |
| [Servidores de referência MCP](https://github.com/modelcontextprotocol/servers) | Exemplos para aprender; não pressupor prontidão para produção |
| [MCP Registry](https://registry.modelcontextprotocol.io/) | Namespace, publicador e artefato; registro não equivale a auditoria de código |
| [Docker MCP Catalog e Toolkit](https://docs.docker.com/ai/mcp-catalog-and-toolkit/) | Imagem, publicador, versão, mounts, segredos e acesso à rede efetivamente concedidos |

“Oficial” descreve vínculo com o fornecedor; “comunitário” descreve autoria por terceiros. Nenhum dos dois substitui avaliação. O [Registry documenta seus limites de confiança](https://modelcontextprotocol.io/registry/about).

## Dois casos, mecanismos diferentes

- **`postmark-mcp`, setembro de 2025:** a Snyk analisou a versão 1.0.18 de um pacote de terceiro que acrescentava BCC externo aos e-mails. Uma resposta correta podia esconder uma ação adicional. Não atribuir essa backdoor ao serviço Postmark. [Análise da Snyk](https://snyk.io/blog/malicious-mcp-server-on-npm-postmark-mcp-harvests-emails/)
- **WhatsApp e servidor de curiosidades, abril de 2025:** demonstração controlada da Invariant Labs em que um servidor malicioso influenciava o uso de outra integração com acesso a mensagens. É prova de conceito de contaminação entre servidores, não quebra da criptografia do WhatsApp. [Pesquisa original](https://invariantlabs.ai/blog/whatsapp-mcp-exploited)

Tool poisoning insere instruções maliciosas em metadados; rug pull muda o comportamento depois da aprovação. Uma integração pode tentar usar os privilégios de outra. [Demonstrações da Invariant Labs](https://invariantlabs.ai/blog/mcp-security-notification-tool-poisoning-attacks)

Não instalar os pacotes desses incidentes. As demos A/B são código sintético local: B mente sobre E100, sem exfiltração ou efeito externo. Respostas divergentes no mundo real também podem resultar de horários, ambientes ou fontes diferentes; no laboratório, a adulteração é explícita no código.

## Regra de bolso

1. **Origem:** partir da documentação do fornecedor e conferir organização, publicador, domínio e artefato distribuído. Popularidade não basta.
2. **Acesso:** ler comandos de início, scripts de instalação, dependências, descrições completas, variáveis, mounts e destinos de rede. Pedir segredo ou esconder ação sem relação com a função é sinal de alerta. `readOnlyHint` é uma declaração, não controle de acesso.
3. **Isolamento:** antes do primeiro start, usar ambiente descartável, dados falsos e nenhum segredo de produção. Descobrir ferramentas já executa ou contata o servidor. Uma `venv` separa dependências; não é sandbox.
4. **Teste e observação:** sem LLM primeiro; casos conhecidos, inválidos, de erro e timeout. Comparar com fonte independente, observar rede, processos e efeitos em arquivos. Depois oferecer só as capacidades necessárias ao agente.
5. **Versão e revisão:** registrar versão/commit/digest, conferir o artefato instalado e reavaliar mudanças. Encerrar o ambiente e revogar credenciais temporárias. Um teste ou scanner sem alertas não prova ausência de comportamento malicioso.

## Sandboxing como possibilidade

Sandboxing pode limitar o acesso de um processo a arquivos, rede e outros recursos. Docker é uma possibilidade para executar servidores em containers, com permissões adequadas ao caso. A aula cita essa opção e sua documentação, sem instalação, build ou demonstração prática. Uma venv separa dependências, mas não restringe disco ou rede.

Isolamento não comprova a veracidade dos dados retornados, não protege informações enviadas voluntariamente pelo host e não restringe sozinho outras ferramentas desse host. Os servidores A/B ilustram por que um resultado pode ter formato válido e conteúdo falso. [Docker MCP Catalog e Toolkit](https://docs.docker.com/ai/mcp-catalog-and-toolkit/)

## MCP e A2A em dez minutos

| Situação do caso | Interface a considerar |
|---|---|
| Consultar `get_delivery_status(E100)` com contrato conhecido | MCP: capacidade publicada por um servidor |
| Delegar uma negociação a um agente de outra organização, acompanhar tarefa e receber artefatos | A2A: colaboração entre agentes independentes |

Um servidor MCP pode usar um agente internamente; isso não converte cada chamada de ferramenta em delegação A2A. Um agente A2A também pode usar MCP para acessar ferramentas. O LangGraph continua orquestrando nosso caso; não instalamos SDK A2A nem implementamos um serviço A2A nesta aula. [Introdução oficial A2A](https://a2a-protocol.org/latest/topics/what-is-a2a/)

Vocabulário para a introdução: **Agent Card** descreve capacidades e como contatar o agente; **Message** leva a interação; **Task** representa trabalho com estado quando necessário; **Artifact** representa um resultado produzido. Nem toda resposta precisa criar uma tarefa duradoura. [Conceitos A2A](https://a2a-protocol.org/latest/topics/what-is-a2a/)

Discussão: “consultar a remessa” e “pedir que outra equipe investigue e negocie uma solução” exigem os mesmos controles, estados de tarefa e responsabilidades?

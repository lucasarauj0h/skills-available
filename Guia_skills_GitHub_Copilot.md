# Guia de skills para GitHub Copilot

Seis projetos, instruções de acionamento no Copilot e exemplos para precificação de curvas, ML, classificação de e-mails, interfaces internas e documentação. O inventário cobre as 27 skills do catálogo Matt Pocock e as 95 skills declaradas no manifesto HVE Core 3.2.2 consultado. Os comandos foram conferidos na documentação e nos repositórios. O comportamento interativo depende da versão do Copilot e das extensões instaladas.

## 1. Onde digitar e o que dispara cada mecanismo

| Mecanismo | Onde você aciona | O que chega ao modelo | Quando se aplica |
|---|---|---|---|
| Skill explícita | `/` no Copilot Chat ou slash dentro da sessão interativa `copilot` | As instruções de `SKILL.md`. Scripts e referências são usados conforme a tarefa. | Quando você seleciona o comando. No VS Code, plugins podem usar `/plugin:skill`. Digite `/` e selecione o nome que aparecer. |
| Skill por relevância | Pedido em linguagem natural no chat | O modelo pode selecionar uma skill a partir da descrição e carregar suas instruções. | Quando a correspondência faz sentido e o projeto não bloqueia invocação pelo modelo. A escolha varia com o contexto. |
| Agente personalizado | Seletor de agente do Copilot Chat ou `/agent` no CLI | O agente assume um papel, um conjunto de instruções e as ferramentas configuradas para aquele fluxo. | Quando você seleciona o agente. Algumas configurações também permitem que ele seja chamado como subagente. |
| Instrução de repositório | Arquivo `.github/copilot-instructions.md` ou `*.instructions.md` com `applyTo` | Regras que orientam a sessão inteira ou regras restritas a certos arquivos. | Conforme a descoberta de instruções e a correspondência dos caminhos no Copilot. |
| Hook | Configuração que associa o evento a um script | O aplicativo executa o script. O que o modelo recebe depende do evento e do formato de resposta aceito. | Quando o evento ocorre e o hook está habilitado. No RTK, o evento típico é antes de uma chamada ao terminal. |
| Comando de terminal | Shell normal, incluindo o terminal integrado do VS Code | Nada chega ao chat automaticamente quando você roda o comando à mão. | Quando você ou o agente executam o binário ou script. Instalar um plugin apenas disponibiliza suas capacidades. |

No **VS Code**, use o Copilot Chat com o agente adequado e procure a skill no menu `/`. `Chat: Open Customizations` na paleta de comandos mostra o que está disponível. No **CLI**, abra `copilot` e use `/skills list` para conferir os nomes carregados. A interface interativa do Copilot e o shell Bash são lugares diferentes. No **Coding Agent do GitHub.com**, o projeto precisa disponibilizar seus arquivos de configuração e dependências ao ambiente remoto. Uma instalação pessoal no VS Code ou no CLI local fica restrita às superfícies que a descobrem.

Se o YAML traz `disable-model-invocation: true`, chame a skill explicitamente. Se traz `user-invocable: false`, o usuário normalmente escolhe o agente ou pede a tarefa, e o recurso é carregado como referência interna. Quando o VS Code mostra um prefixo de plugin, copie o comando completo do menu. Essa distinção também explica por que abrir um chat comum ou aceitar uma sugestão de autocomplete não dispara o mesmo fluxo que chamar uma skill no modo de agente.

[Skills no VS Code](https://code.visualstudio.com/docs/agent-customization/agent-skills) · [Plugins no VS Code](https://code.visualstudio.com/docs/agent-customization/agent-plugins) · [Skills no Copilot CLI](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/add-skills) · [Eventos de hook do Copilot](https://docs.github.com/en/copilot/reference/hooks-reference)

## 2. Matt Pocock Skills

O pacote divide o trabalho em **decisão, especificação, execução e feedback**. Ele faz o agente esclarecer o comportamento desejado antes de alterar o código e validar mudanças em unidades pequenas. Uma sessão de perguntas custa tempo e tokens agora. O ganho esperado vem de evitar a especificação errada, reduzir o contexto necessário na implementação e detectar regressões cedo.

### Instalação e primeiro uso

No shell, para instalar pelo Copilot CLI:

```bash
copilot plugin marketplace add mattpocock/skills
copilot plugin install mattpocock-skills@mattpocock
```

No VS Code, o repositório também indica `Chat: Install Plugin From Source` com a URL `https://github.com/mattpocock/skills`. O VS Code pode descobrir plugins instalados pelo CLI. Use uma rota de instalação por ambiente para evitar comandos duplicados. Abra o repositório e procure `setup-matt-pocock-skills` no menu. Rode uma vez por projeto para registrar o tracker, os rótulos de triagem e o local do glossário e dos ADRs. O autor oferece um tracker em Markdown local, útil para experimentar sem criar issues externas.

### Aplicação completa em precificação

1. **Definir o produto.** Rode `grill-with-docs` com a combinação de instrumentos e regras que você conhece. Resolva o significado de cotação válida, data-base, calendário, fechamento e ausência de preços. Um ADR pode registrar como tratar datas fora da curva. `prototype` é útil se a decisão depender de ver duas alternativas lado a lado.
2. **Converter em trabalho.** `to-spec` sintetiza o que já foi decidido e pode publicar no tracker configurado. `to-tickets` cria entregas verticais com dependências, por exemplo receber uma cotação, construir a curva e devolver um cenário com resultado auditável antes de adicionar a próxima família de instrumentos.
3. **Implementar com evidência.** `implement` trabalha um ticket. `implement-spec` lê o grafo de dependências e pode distribuir tickets já desbloqueados a subagentes. O paralelismo depende das ferramentas e permissões do Copilot. Essa execução coordenada ainda usa os modelos disponíveis no aplicativo. O catálogo não promete escolher automaticamente a melhor família de modelo para cada tarefa.
4. **Validar e manter.** `tdd` pode começar por um caso conhecido de feriado ou de interpolação. `code-review` avalia o diff segundo a especificação e os padrões do projeto. `pr` organiza evidência para a revisão. `retro` identifica dificuldades de navegação, testes ausentes e regras que valeria automatizar.

Seu classificador de e-mails segue o mesmo fluxo. O glossário pode definir o que conta como instrução operacional, consulta, pedido ambíguo ou mensagem que exige revisão humana. Um ticket vertical pode usar exemplos rotulados, registrar erros por categoria e mostrar o que o agente deve fazer com baixa confiança.

### Catálogo completo do Matt Pocock

**Explícita** indica que o `SKILL.md` desativa a seleção automática pelo modelo. **Ambas** indica que o modelo pode selecionar a skill pela relevância e você pode chamá-la. No chat, procure o nome mostrado, com o prefixo do plugin se houver.

| Skill | Acionamento | O que faz e quando usar |
|---|---|---|
| `ask-matt` | Explícita | Recomenda a próxima skill e a ordem de trabalho. Use se você ainda estiver decidindo entre entrevista, protótipo, especificação e implementação. |
| `grill-with-docs` | Explícita | Entrevista você sobre o plano e registra vocabulário e decisões no repositório. Use antes de codificar regras que a mesa precisa definir. |
| `triage` | Explícita | Processa issues conforme o estado e os papéis de triagem definidos no projeto. Use para distinguir casos prontos de casos que ainda precisam de decisão. |
| `improve-codebase-architecture` | Explícita | Examina módulos e interfaces, apresenta candidatos num relatório HTML e aprofunda a opção selecionada. Use se alterações em calendários, curvas e dados sempre se espalham pelos mesmos arquivos. |
| `setup-matt-pocock-skills` | Explícita | Configura tracker, rótulos e documentação de domínio. Use na primeira adoção ou quando essas convenções mudarem. |
| `to-spec` | Explícita | Consolida uma conversa já resolvida em uma especificação e a publica no tracker configurado. Defina o destino antes de invocar. |
| `to-tickets` | Explícita | Divide uma especificação ou conversa em entregas verticais e registra o que bloqueia cada ticket. Use para tornar o plano executável por etapas. |
| `implement` | Explícita | Implementa uma parte de trabalho a partir de tickets ou especificação, com testes e revisão. Use quando quer acompanhar uma mudança de cada vez. |
| `implement-spec` | Explícita | Coordena toda a implementação numa branch de integração e delega trabalho independente quando possível. Use quando os tickets já têm dependências e critérios de conclusão. |
| `wayfinder` | Explícita | Cria um mapa de decisões em issues e resolve dúvidas uma a uma ao longo de múltiplas sessões. Use antes de uma migração cujo caminho ainda é incerto. |
| `retro` | Explícita | Revisa a sessão e sugere melhorias em navegação, testes e instruções. Use após uma execução em que o agente se perdeu ou repetiu verificações. |
| `prototype` | Ambas | Constrói um protótipo descartável de lógica ou alternativas de interface. Use para decidir como representar a curva ou o estado de baixa confiança antes de integrar. |
| `diagnosing-bugs` | Ambas | Cria uma reprodução, reduz o caso, formula hipóteses, instrumenta, corrige e testa recorrência. Use em diferenças difíceis de explicar entre duas safras de dados ou versões de uma curva. |
| `research` | Ambas | Pesquisa fontes primárias e registra evidência citada em Markdown. Pode delegar a pesquisa em segundo plano se o aplicativo permitir. |
| `tdd` | Ambas | Trabalha em ciclos pequenos de teste que falha, implementação e refatoração. Use em regras com exemplos verificáveis, como ajustes de calendário. |
| `domain-modeling` | Ambas | Questiona conceitos do domínio e testa casos-limite para atualizar vocabulário e decisões. Use para separar preço observado, preço inferido e preço validado. |
| `codebase-design` | Ambas | Procura interfaces pequenas que encapsulam a lógica e permitem testar o comportamento. Use para separar o algoritmo de curva do acesso ao provedor. |
| `code-review` | Ambas | Revisa aderência ao requisito e qualidade do código em eixos separados. Pode usar subagentes independentes para as duas leituras. |
| `pr` | Ambas | Estrutura o corpo do PR com resumo, demonstração e avaliação de alcance e reversibilidade. Use ao preparar a mudança para revisão. |
| `wizard` | Ambas | Cria um roteiro Bash interativo para etapas que dependem de uma pessoa, como configurar credenciais ou concluir uma troca de integração. |
| `grill-me` | Explícita | Conduz um interrogatório de decisões sem exigir repositório ou documentação persistente. Use para testar uma ideia que ainda está na conversa. |
| `handoff` | Explícita | Produz um resumo de transição que aponta para os artefatos existentes. A skill grava no diretório temporário do sistema. Use ao trocar de agente naquela máquina. |
| `teach` | Explícita | Mantém um diretório de aulas, referências e progresso para ensino em várias sessões. Serve para estudar, por exemplo, avaliação de RAG com exercícios graduais. |
| `to-questionnaire` | Explícita | Cria um questionário Markdown para alguém que detém a informação. Use para obter regras operacionais de um trader ou dono de dados sem inventá-las. |
| `wait-what` | Explícita | Reformula uma explicação usando o contexto que faltou e, quando há, o glossário. Use quando a IA explicou o resultado sem mostrar o mecanismo. |
| `grilling` | Ambas | Fornece a técnica de entrevista usada por outros fluxos de decisão. Útil para aprofundar uma decisão específica sem iniciar um processo maior. |
| `writing-for-agents` | Ambas | Estrutura documentos que agentes vão consumir. Use para escrever um `AGENTS.md` ou uma skill que aponta para fontes específicas e descreve quando carregar cada referência. |

[Repositório e catálogo](https://github.com/mattpocock/skills) · [Skill implement-spec](https://github.com/mattpocock/skills/blob/main/skills/engineering/implement-spec/SKILL.md)

## 3. Humanizer

Instale no shell. No Copilot Chat ou na sessão interativa do CLI, chame `/humanizer` pelo nome mostrado.

```bash
npx skills add blader/humanizer --skill humanizer -a github-copilot -g
```

A skill é um procedimento de edição em Markdown. O modelo lê o texto inteiro, identifica padrões fortes e fracos, reescreve e confere fatos, números, citações e nomes. Com trecho colado, o fluxo pode mostrar a primeira versão, os problemas restantes e a versão final. Com um caminho de arquivo, instrui a editar a prosa e preservar blocos de código, links, metadados e dados. Uma amostra autêntica sua tem prioridade sobre várias regras genéricas de estilo.

| Aplicação | Pedido possível | O que revisar no resultado |
|---|---|---|
| Notas de Tesouraria | `/humanizer Revise docs/nota_curva.md. Preserve números, ressalvas e o grau de certeza.` | Se a linguagem manteve a distinção entre cenário, previsão e fato. |
| PR e documentação | `/humanizer Revise a descrição do PR para quem mantém a ingestão. Preserve os comandos.` | Se a revisão preservou dependências, passos de reprodução e limites. |
| E-mail interno | `/humanizer Use estes dois parágrafos como amostra da minha voz. Reescreva o rascunho abaixo para a mesa.` | Se a decisão pedida e o prazo ficaram visíveis e se a voz soa sua. |

**Onde está o ganho.** Tempo de revisão humana e clareza editorial. A reescrita pode acrescentar uma rodada de geração. O projeto aponta 16 preferências em 16 comparações cegas específicas, com juízes que eram modelos. Esse teste não estabelece desempenho para relatórios financeiros em português. Como você já usa regras explícitas de tom, a principal diferença é ter uma etapa de revisão do texto inteiro e uma conferência das afirmações antes da entrega. A skill não se comporta como filtro global nem é disparada por `git status`.

[Humanizer](https://github.com/blader/humanizer) · [Protocolo de edição](https://github.com/blader/humanizer/blob/main/SKILL.md) · [Comparação publicada](https://github.com/blader/humanizer/issues/229)

## 4. Graphify

No shell, instale a ferramenta e selecione a integração do seu ambiente. O pacote Python se chama `graphifyy` e o executável é `graphify`.

```bash
uv tool install graphifyy
graphify vscode install
# Para Copilot CLI, use esta integração no lugar da de VS Code
graphify install --platform copilot
```

Abra o projeto no Copilot e chame `/graphify .` para fazer o primeiro mapa. O agente pode começar com a visão geral e usar consultas menores para perguntas específicas. Se precisar contornar descoberta da skill, a CLI pode consultar um grafo que já existe. Use o prompt do chat para chamar a skill e o shell para os comandos abaixo.

```bash
graphify query "Onde a curva é construída e quais módulos usam seu resultado?"
graphify path "CurvaFutura" "PainelDeCenarios"
graphify explain "CalendarioDeLiquidacao"
graphify update .
```

- **Mapa de fronteiras.** Identifique onde termina a ingestão, onde começam a validação e o cálculo e o que publica no painel. Isso ajuda o agente a trabalhar numa interface real sem ler o monorepo inteiro de saída.
- **Impacto de uma mudança.** Antes de trocar um contrato, siga os consumidores de uma função, uma classe ou um esquema. Verifique os arquivos dos caminhos encontrados. Dependências dinâmicas e notebooks encadeados por convenção podem exigir investigação complementar.
- **Onboarding e explicação.** Mostre um módulo pelo grafo ou pelo relatório e peça que o Copilot confirme a explicação com código e testes. O grafo identifica relações extraídas e inferidas. A classificação de uma aresta ajuda a decidir onde verificar.
- **Vínculo código e documentação.** Código sozinho pode ser analisado localmente com Tree-sitter. Incluir interpretação semântica de PDFs, documentos ou imagens pode enviar os insumos ao provedor escolhido. Confirme o modo antes de incluir código e material interno. MCP é uma integração opcional e distinta da CLI local.
- **Atualização.** `graphify update .` atualiza o grafo. `graphify watch` exige o extra de monitoramento e fica ativo enquanto roda. O instalador opcional de hooks do Git cobre eventos documentados, como commit e checkout. Atualização do índice e consulta ao índice são dois momentos diferentes.

**Onde está o ganho.** Recuperação de relações e cobertura em perguntas arquiteturais. No teste do projeto em ERPNext, com seis perguntas, a cobertura de fatos subiu de 70,8% para 82,0% sobre a busca com `grep` e leitura. O cenário com grafo ainda usou cerca de 140 mil tokens por pergunta. O resultado não mede economia geral frente a uma busca bem delimitada. No Copilot, trate a instrução de consultar o grafo como orientação. O bloqueio de leituras do modo estrito que o README documenta para Claude Code tem configuração própria.

[Graphify](https://github.com/Graphify-Labs/graphify) · [Como ele funciona](https://docs.graphify.com/concepts/architecture) · [Benchmark publicado pelo projeto](https://github.com/Graphify-Labs/graphify/blob/v8/BENCHMARKS.md)

## 5. Taste Skill

O repositório atual entrega `design-taste-frontend`. As coleções antigas e as skills de geração de imagens foram movidas para repositórios separados pelo autor. O arquivo de instruções pode ser descoberto pelo Copilot quando a tarefa está no escopo.

```bash
npx skills add Leonxlnx/taste-skill --skill design-taste-frontend -a github-copilot -g
```

No Agent do VS Code ou Copilot CLI, procure `/design-taste-frontend`. Exemplo de pedido: `Crie uma página de explicação do pipeline de curvas. O público é a mesa. Mostre entradas, etapas, saídas, política de exceções e última atualização. Use a identidade existente, priorize legibilidade e passe pelas verificações no navegador.`

| Etapa | O que a IA faz | O que se ganha |
|---|---|---|
| Brief e auditoria | Identifica público e ação principal. Se há uma página existente, inspeciona antes de mexer. | Evita refazer a interface sem entender a navegação ou o que precisa permanecer. |
| Sistema visual | Seleciona tipografia, paleta, layout e imagens adequadas ao tipo de página. Usa ativos existentes quando fazem parte do projeto. | Dá consistência visual a seções que seriam geradas de forma independente. |
| Implementação | Trabalha na stack existente ou no template em projeto vazio. | Reduz trabalho manual de montar a primeira versão. |
| Verificação | Executa scripts Node em Chrome, Edge ou Chromium, com renderização em larguras distintas, screenshots e inspeção de layout, texto e desempenho. | Encontra overflow, problemas de contraste, alinhamento e falhas de visualização antes da entrega. |
| Gate | A IA roda `gate.mjs` sobre a página e corrige o que o script reporta dentro dos limites do fluxo. | Tem uma verificação reproduzível antes de anunciar a entrega. |

No Copilot, peça a execução dos scripts e confira o resultado do gate. O hook de encerramento embutido está documentado para Claude Code. No seu painel interno, use o kit para a página de apresentação, documentação interativa e validação responsiva. Para a tela de decisão em si, fixe no pedido se precisam aparecer dados, tabelas densas, estados operacionais e exceções. O projeto é fortemente voltado a sites de apresentação e suas preferências visuais podem não se adequar a um terminal de mercado.

[Taste Skill](https://github.com/Leonxlnx/taste-skill) · [Instruções e scripts](https://github.com/Leonxlnx/taste-skill/blob/main/skills/taste-skill/SKILL.md)

## 6. Microsoft HVE Core

HVE Core empacota skills, agentes e instruções. Em uma sessão do Copilot, você pode selecionar um agente do pacote, chamar uma skill isolada ou receber uma regra aplicada àquele caminho. A existência de 95 skills no manifesto não significa que 95 instruções entram no contexto a cada tarefa.

```bash
copilot plugin marketplace add microsoft/hve-core
copilot plugin install hve-core@hve-core
```

No VS Code, você também pode abrir `Chat: Open Customizations` e adicionar o marketplace `microsoft/hve-core`. Abra o seletor de agentes para escolher **RPI Agent**, **Data Science and Engineering Coach** ou outro agente do pacote. Para uma skill invocável, use o nome sugerido no menu, por exemplo `/hve-core:rpi-research`. No CLI, `/skills list` e `/agent` ajudam a conferir o que a sua sessão carregou. Alguns fluxos de tracker, design, mídia e infraestrutura dependem de ferramentas, conexões ou credenciais específicas.

### RPI em uma mudança real de engenharia

Um exemplo de abertura no **RPI Agent**: `Leve o cálculo de curvas do notebook para um módulo testável. Quero definir critérios de equivalência antes de mover código. Use os notebooks e testes existentes como evidência e marque as escolhas que eu preciso aprovar.`

1. **Research.** O agente só abre nova investigação se a evidência atual for insuficiente. Pode comparar a implementação do notebook, o calendário, o formato de data e os dados de referência. A análise de pesquisa é somente leitura quanto ao código.
2. **Plan.** Converte as diferenças em passos verificáveis. Exemplo de aceite: uma bateria de curvas de referência precisa retornar resultados dentro de tolerâncias acordadas para cada faixa de vencimento.
3. **Implement.** Usa um plano aprovado e registra mudanças ou desvios. O usuário pode acionar essa fase diretamente para continuar um plano existente.
4. **Review e follow-up.** Revê o que foi entregue em relação ao plano e registra lacunas. `rpi-refine` é útil para examinar oportunidades de simplificação após a implementação. `rpi-walkthrough` explica como a mudança funciona usando código e artefatos.

**Ganho.** Critérios e decisões rastreáveis, reutilização de pesquisa e revisão com evidência. Há custo adicional de etapas e artefatos. A vantagem cresce quando várias pessoas precisam auditar ou retomar a mudança.

### Data Science and Engineering Coach

Selecione o agente e diga **qual trabalho quer produzir**. Boa parte das skills da família é interna. O agente carrega a referência adequada quando o trabalho é confirmado. Use estas distinções para pedir o fluxo certo.

| Trabalho | Como pedir | Resultado esperado |
|---|---|---|
| Catálogo | Inventarie entidades, origem, donos, campos sensíveis, relações e uso permitido na precificação. | Catálogo de fontes e relações documentadas. |
| Viabilidade | Avalie se os e-mails históricos permitem estimar erro por classe, mesa e período. Mostre lacunas. | Estudo com hipóteses, qualidade da evidência, limitações e recomendação de próximos testes. |
| DataOps | Especifique validações na ingestão e na transformação, separando invariantes de monitoramento de drift. | Regras para esquema, unicidade, ordem temporal, faltantes e mudança de distribuição. |
| Análise | Monte um notebook de erro de preço por instrumento e tenor com gráficos adequados e ordenação de seções. | EDA ou dashboard analítico preparado com checagens de legibilidade, estado e validação. |
| Experimentação de ML | Compare baseline e modelos com partição temporal, versões de dados e repetição controlada. | Protocolo de experimentação e rastreabilidade de dados, parâmetros, métricas e resultados. |
| Avaliação de agente ou LLM | Monte um conjunto rotulado para o classificador de e-mails com casos ambíguos, negativos e de baixa confiança. | Dataset de avaliação com contrato, distribuição de dificuldade, critérios e métricas. |
| Dados sintéticos | Chame `synth-data-generate` pelo menu e peça exemplos sintéticos depois da checagem prévia do fluxo. | Notebook de geração com dados fictícios e critérios de validação definidos. |

No seu caso, um classificador treinado para prever categorias de e-mail entra em **experimentação de ML**. Se o que você quer avaliar é um agente que lê o e-mail, interpreta intenção e decide um próximo passo, use **evaluation-design** pelo Coach. Em ambos os casos, declare o custo de falsos positivos e falsos negativos por categoria. A métrica precisa refletir a decisão que virá depois da classificação.

### Outros agentes e padrões que se encaixam

- **Revisão.** Faça uma revisão funcional antes de publicar. Dê ao agente escopo, diff e critérios e trate segurança, desempenho, privacidade e Responsible AI como dimensões a selecionar quando relevantes.
- **Planejamento e arquitetura.** Use ADR para uma decisão, C4 para as fronteiras e o planejador de requisitos ou de backlog para transformar o escopo em trabalho. Planejar o tracker e escrever nele são operações distintas.
- **Fairness e governança.** Use o planejador de Responsible AI para organizar impactos, grupos afetados, controles e evidência. Use o fluxo de experimentação para medir seu objetivo nas matrizes de custo por grupo e classe. Uma etapa organiza a avaliação de impacto. A outra mede desempenho e trade-offs.
- **Causa raiz.** Para uma piora em produção, forme hipóteses e ligue cada teste à evidência disponível. Dados por coorte podem ajudar a localizar a mudança. A hipótese causal ainda depende de delineamento, evidência e contexto operacional.
- **Adaptação local.** `hve-builder` ajuda a criar regras, skills e agentes próprios. Vale quando o fluxo já precisa respeitar convenções persistentes da equipe, como fonte de preços, critérios de atualização e evidências exigidas na revisão.

[HVE Core](https://github.com/microsoft/hve-core) · [Inventário oficial](https://microsoft.github.io/hve-core/docs/plugins/hve-core/) · [RPI](https://github.com/microsoft/hve-core/tree/main/docs/rpi) · [Catálogo oficial de skills](https://microsoft.github.io/hve-core/docs/reference/skills/) · [Manifesto](https://github.com/microsoft/hve-core/blob/main/plugin.json)

## 7. Planning with Files

A unidade de trabalho é um plano ativo com três arquivos. `task_plan.md` guarda etapas e estado. `findings.md` reúne evidências, decisões e hipóteses descartadas. `progress.md` guarda operações, erros e resultados de teste. Após abrir nova sessão, o agente recupera o ponto de retomada a partir desses arquivos.

### Acionamento no Copilot

Para usar só as instruções e templates:

```bash
npx skills add OthmanAdi/planning-with-files --skill planning-with-files -a github-copilot -g
```

No Copilot, confira `/planning-with-files` no menu e peça para iniciar ou recuperar o plano. `/pwf` é um atalho distribuído em integrações próprias do projeto. A presença desse alias deve ser confirmada no menu antes de depender dele. Para habilitar automação no Copilot, use o processo específico do repositório. Ele instala a skill em `.github/skills/planning-with-files/` e a configuração e os scripts correspondentes em `.github/hooks/`. Revise a configuração do projeto se já houver outros hooks ali.

| Evento do Copilot | O que a integração faz |
|---|---|
| `sessionStart` | Pode devolver contexto selecionado dos arquivos do plano ativo. A recuperação automática usa o estado no projeto. |
| `preToolUse` | Esse adaptador retorna um objeto vazio. |
| `postToolUse` | Pode lembrar o agente de atualizar a documentação do plano depois de editar arquivos. |
| `agentStop` | Verifica o estado de conclusão. A possibilidade de reabrir a execução ou impedir encerramento depende do modo e do suporte do Copilot. |

**Aplicação profunda.** Numa investigação de desvio de preço, coloque no plano as etapas de reprodução, alinhamento de horários, validação do calendário, comparação de interpoladores e validação final. Registre em `findings.md` as hipóteses que já falharam e em `progress.md` os comandos e resultados. Na retomada, diga `Leia task_plan.md, findings.md e progress.md. Continue da fase em andamento após conferir a última evidência.` Numa migração de notebooks, registre por arquivo saída esperada, status, erro e evidência de equivalência para reduzir repetição entre sessões.

**Onde está o ganho.** Menos reorientação após compactação ou sessão nova. O teste interno marcou 5,0 contra 13,3 turnos em média numa versão anterior que também recuperava histórico de conversa. A recuperação padrão atual baseada em arquivos ainda não foi comparada pelo mesmo protocolo, conforme o README. A escrita de checkpoints também tem custo. Em uma alteração pequena e isolada, as três trilhas podem ser mais trabalho que a própria tarefa.

[Repositório](https://github.com/othmanadi/planning-with-files) · [Instalação para Copilot e eventos](https://github.com/othmanadi/planning-with-files/blob/master/docs/copilot.md)

## 8. Combinações para o seu trabalho

| Objetivo | Ponto de entrada | Complemento que resolve outro problema |
|---|---|---|
| Descobrir requisitos de uma curva nova | Matt Pocock `grill-with-docs` | Graphify se a lógica existente estiver espalhada pelo repositório. |
| Implantar precificação com revisão formal | HVE RPI | Graphify para navegar dependências e RTK para logs extensos de teste. |
| Comparar modelos de classificação de e-mails | HVE Data Science and Engineering Coach | Matt Pocock `grill-with-docs` se falta definir categorias e regras de encaminhamento. |
| Retomar uma investigação ou migração em vários dias | Planning with Files | Matt Pocock `diagnosing-bugs` para o método de reprodução e teste de hipóteses. |
| Apresentar um módulo de estratégia no frontend | Taste Skill para a página e a validação visual | Humanizer para revisar a narrativa e Graphify para rastrear o dado apresentado. |
| Entregar uma nota metodológica que mantém a sua voz | Humanizer | HVE `documentation` quando a documentação precisa verificar consistência com o repositório. |

Escolha um lugar principal para o estado do trabalho. HVE RPI, Planning with Files e o sistema de tickets do Matt Pocock podem registrar progresso e decisões. Se combinar os três, defina onde ficam os critérios, o que já foi testado e a próxima ação, e ligue os demais documentos por referência.



## 9. Inventário das 95 skills do HVE Core

O inventário corresponde às entradas em `skills` no manifesto 3.2.2 consultado. O nome de cada skill leva ao seu `SKILL.md` de origem. O campo de acionamento deriva dos metadados dessa skill e pressupõe que o Copilot carregou o componente.

| Acionamento | Como usar |
|---|---|
| **Explícita** | Procure a skill no menu `/`. O modelo está impedido de selecioná-la automaticamente. |
| **Ambas** | Pode usar o menu ou pedir a tarefa e deixar o Copilot avaliar a relevância. Dependências e etapas de confirmação continuam valendo. |
| **Interna** | Peça a tarefa ao agente correspondente. A skill foi ocultada do menu e funciona como referência ou etapa do fluxo. |

[Catálogo oficial](https://microsoft.github.io/hve-core/docs/reference/skills/) · [Manifesto do plugin](https://github.com/microsoft/hve-core/blob/main/plugin.json)

### Acessibilidade

| Skill | Acionamento | Tarefa e aplicação |
|---|---|---|
| [`accessibility`](https://github.com/microsoft/hve-core/blob/main/.github/skills/accessibility/accessibility/SKILL.md) | Interna | Reúne critérios de acessibilidade visual, cognitiva e de interação. Use pelo fluxo de acessibilidade para validar contraste, teclado e leitura do painel. |
| [`accessibility-coverage-matrix`](https://github.com/microsoft/hve-core/blob/main/.github/skills/accessibility/accessibility-coverage-matrix/SKILL.md) | Explícita | Constrói uma matriz de critérios, superfícies e evidências. Use para saber quais regras já foram verificadas em cada tela. |

### Padrões de código

| Skill | Acionamento | Tarefa e aplicação |
|---|---|---|
| [`code-review`](https://github.com/microsoft/hve-core/blob/main/.github/skills/coding-standards/code-review/SKILL.md) | Ambas | Compara um PR, branch, commit ou alteração local com foco funcional. Selecione dimensões adicionais como desempenho ou privacidade quando fizerem parte do escopo. |
| [`hve-artifact-authoring`](https://github.com/microsoft/hve-core/blob/main/.github/skills/coding-standards/hve-artifact-authoring/SKILL.md) | Ambas | Cria e valida os próprios agentes, instruções e skills do HVE. Use ao contribuir com um componente que precisa seguir as convenções do repositório HVE. |
| [`python-foundational`](https://github.com/microsoft/hve-core/blob/main/.github/skills/coding-standards/python-foundational/SKILL.md) | Interna | Fornece convenções e práticas de qualidade em Python. Use pelo agente quando uma biblioteca de precificação precisar de API clara, testes e tratamento de erros. |

### Ciência e engenharia de dados

| Skill | Acionamento | Tarefa e aplicação |
|---|---|---|
| [`analysis-authoring`](https://github.com/microsoft/hve-core/blob/main/.github/skills/data-science-engineering/analysis-authoring/SKILL.md) | Interna | Organiza EDA e dashboards, incluindo escolha de gráficos, estado e checagens. Use pelo Coach para comparar erros de curva por dia, instrumento e tenor. |
| [`data-catalog`](https://github.com/microsoft/hve-core/blob/main/.github/skills/data-science-engineering/data-catalog/SKILL.md) | Interna | Registra entidades, fontes, relações e campos sensíveis no contrato de catálogo. Use pelo Coach para mapear cotação, instrumento, curva e cenário. |
| [`data-science-engineering-foundation`](https://github.com/microsoft/hve-core/blob/main/.github/skills/data-science-engineering/data-science-engineering-foundation/SKILL.md) | Interna | Mantém estado, retomada e ciclo de jobs do Coach. Entra quando o Coach gerencia um trabalho de dados em mais de uma etapa. |
| [`dataops`](https://github.com/microsoft/hve-core/blob/main/.github/skills/data-science-engineering/dataops/SKILL.md) | Interna | Orienta camadas e testes de dados e distingue validações de drift. Use para checar esquema na ingestão e invariantes nas transformações de mercado. |
| [`evaluation-design`](https://github.com/microsoft/hve-core/blob/main/.github/skills/data-science-engineering/evaluation-design/SKILL.md) | Interna | Desenha conjuntos de avaliação para sistemas de IA, com amostras, dificuldade e métricas. Use pelo Coach para avaliar um agente de triagem de e-mails. |
| [`feasibility`](https://github.com/microsoft/hve-core/blob/main/.github/skills/data-science-engineering/feasibility/SKILL.md) | Interna | Estrutura estudos de viabilidade com evidência e linhagem. Use pelo Coach antes de prometer uma métrica que as fontes atuais talvez não permitam estimar. |
| [`ml-experimentation`](https://github.com/microsoft/hve-core/blob/main/.github/skills/data-science-engineering/ml-experimentation/SKILL.md) | Interna | Orienta experimentos, rastreabilidade e preparação para produção. Use pelo Coach para comparar baseline e modelos com versões de dados e partição temporal. |
| [`synth-data-generate`](https://github.com/microsoft/hve-core/blob/main/.github/skills/data-science-engineering/synth-data-generate/SKILL.md) | Explícita | Gera, em notebook, dados sintéticos após a etapa prévia do DataOps. Use para construir exemplos fictícios de categorias raras e validar a distribuição produzida. |

### Design Thinking e UX

| Skill | Acionamento | Tarefa e aplicação |
|---|---|---|
| [`demo-setup`](https://github.com/microsoft/hve-core/blob/main/.github/skills/design-thinking/demo-setup/SKILL.md) | Ambas | Prepara demonstrações do Design Thinking com persona simulada e protótipo. Use para ensaiar uma sessão de descoberta. |
| [`dt-coaching-foundation`](https://github.com/microsoft/hve-core/blob/main/.github/skills/design-thinking/dt-coaching-foundation/SKILL.md) | Interna | Fornece ao Coach as regras de facilitação, sequência e qualidade. Entra durante uma sessão estruturada de Design Thinking. |
| [`dt-curriculum`](https://github.com/microsoft/hve-core/blob/main/.github/skills/design-thinking/dt-curriculum/SKILL.md) | Interna | É a referência dos nove módulos de formação em Design Thinking. Use como material de aprendizagem via Coach. |
| [`dt-figma-export`](https://github.com/microsoft/hve-core/blob/main/.github/skills/design-thinking/dt-figma-export/SKILL.md) | Ambas | Exporta artefatos de Design Thinking para Figma ou FigJam pelo MCP correspondente. Use para revisão colaborativa quando a conexão estiver configurada. |
| [`dt-methods`](https://github.com/microsoft/hve-core/blob/main/.github/skills/design-thinking/dt-methods/SKILL.md) | Interna | Reúne os métodos e técnicas do Coach em diferentes setores. Entra quando o Coach escolhe a técnica apropriada à etapa. |
| [`dt-rpi-integration`](https://github.com/microsoft/hve-core/blob/main/.github/skills/design-thinking/dt-rpi-integration/SKILL.md) | Interna | Transforma evidência de Design Thinking em insumo para pesquisa, plano, implementação e revisão do RPI. Use quando um protótipo precisa virar tarefa técnica. |
| [`ux-artifacts`](https://github.com/microsoft/hve-core/blob/main/.github/skills/design-thinking/ux-artifacts/SKILL.md) | Ambas | Produz mapas de jornada, necessidades, estrutura, inclusão ou handoff. Use para mapear o que o trader faz do alerta até a decisão. |
| [`ux-coaching`](https://github.com/microsoft/hve-core/blob/main/.github/skills/design-thinking/ux-coaching/SKILL.md) | Ambas | Conduz a formulação do problema, crítica de design ou preparação de um argumento para stakeholders. Use para revisar uma tela existente e entender suas falhas. |

### Relatórios de acompanhamento

| Skill | Acionamento | Tarefa e aplicação |
|---|---|---|
| [`engagement-report-conventions`](https://github.com/microsoft/hve-core/blob/main/.github/skills/engagement-reporting/engagement-report-conventions/SKILL.md) | Interna | Padroniza termos, fontes e uso de dados no relatório de engagement. É carregada pelo gerador e por componentes auxiliares. |
| [`engagement-report-council-critique`](https://github.com/microsoft/hve-core/blob/main/.github/skills/engagement-reporting/engagement-report-council-critique/SKILL.md) | Explícita | Revisa evidências do relatório de forma independente, em sessão separada quando necessário. Use antes de circular um relatório que precisa de contestação. |
| [`engagement-reporting`](https://github.com/microsoft/hve-core/blob/main/.github/skills/engagement-reporting/engagement-reporting/SKILL.md) | Ambas | Gera relatório periódico a partir de fontes e oferece rascunho no Outlook se configurado. Serve para sintetizar andamento, riscos e entregas. |

### Experimentais, mídia e instrumentação

| Skill | Acionamento | Tarefa e aplicação |
|---|---|---|
| [`caveman`](https://github.com/microsoft/hve-core/blob/main/.github/skills/experimental/caveman/SKILL.md) | Explícita | Reduz o tamanho da resposta com um estilo deliberadamente telegráfico. Use para respostas técnicas curtas e desative ao preparar documentação explicativa. |
| [`copilot-otel-metrics`](https://github.com/microsoft/hve-core/blob/main/.github/skills/experimental/copilot-otel-metrics/SKILL.md) | Explícita | Prepara captura OpenTelemetry e visualização local ou organizacional. Use para medir o uso do Copilot numa instalação administrada. |
| [`cspell-config`](https://github.com/microsoft/hve-core/blob/main/.github/skills/experimental/cspell-config/SKILL.md) | Explícita | Ajusta vocabulário, dicionários, arquivos ignorados e validação do corretor ortográfico. Use para termos como tenor e interpolador. |
| [`customer-card-render`](https://github.com/microsoft/hve-core/blob/main/.github/skills/experimental/customer-card-render/SKILL.md) | Ambas | Transforma artefatos de Design Thinking em YAML para slides sobre clientes ou usuários. Use ao preparar uma síntese de persona para uma apresentação. |
| [`demo-video`](https://github.com/microsoft/hve-core/blob/main/.github/skills/experimental/demo-video/SKILL.md) | Ambas | Monta clipes, transições e narração em MP4 via FFmpeg. Use para uma demonstração gravada do painel. |
| [`hve-demo-material`](https://github.com/microsoft/hve-core/blob/main/.github/skills/experimental/hve-demo-material/SKILL.md) | Ambas | Cria materiais de demonstração com níveis distintos de profundidade. Use ao preparar versões introdutória e técnica do mesmo fluxo. |
| [`hve-slides`](https://github.com/microsoft/hve-core/blob/main/.github/skills/experimental/hve-slides/SKILL.md) | Ambas | Cria, revisa e renderiza decks HTML. Use para apresentar resultados, preparar uma sessão ou criar slides navegáveis no navegador. |
| [`mural`](https://github.com/microsoft/hve-core/blob/main/.github/skills/experimental/mural/SKILL.md) | Ambas | Usa um CLI Python para consultar e editar áreas de trabalho e widgets quando a API Mural está configurada. Use para consolidar uma oficina visual. |
| [`tts-voiceover`](https://github.com/microsoft/hve-core/blob/main/.github/skills/experimental/tts-voiceover/SKILL.md) | Ambas | Produz narração de notas YAML com Azure AI Speech e ajustes de pronúncia. Use para dar voz a uma demonstração com notas prontas. |
| [`video-to-gif`](https://github.com/microsoft/hve-core/blob/main/.github/skills/experimental/video-to-gif/SKILL.md) | Ambas | Converte vídeo ou clipe em GIF otimizado com FFmpeg. Use para incluir uma interação curta em documentação. |
| [`vscode-playwright`](https://github.com/microsoft/hve-core/blob/main/.github/skills/experimental/vscode-playwright/SKILL.md) | Ambas | Captura screenshots do editor ou trechos animados via Playwright. Use para produzir evidência visual de uma sequência de trabalho. |

### Operações de desenvolvimento e customização

| Skill | Acionamento | Tarefa e aplicação |
|---|---|---|
| [`architecture-diagrams`](https://github.com/microsoft/hve-core/blob/main/.github/skills/hve-core/architecture-diagrams/SKILL.md) | Ambas | Renderiza infraestrutura declarada ou relações de catálogo de dados em Mermaid ou ASCII conforme o pedido. Use para mapear ingestão e armazenamento. |
| [`c4-architecture`](https://github.com/microsoft/hve-core/blob/main/.github/skills/hve-core/c4-architecture/SKILL.md) | Ambas | Documenta arquitetura nos níveis de contexto, contêiner e componente e pode incluir implantação. Use para separar a visão da mesa da visão de engenharia. |
| [`documentation`](https://github.com/microsoft/hve-core/blob/main/.github/skills/hve-core/documentation/SKILL.md) | Ambas | Audita, valida e escreve documentação e identifica divergência com o repositório. Use para conferir se um guia de execução acompanhou a versão nova. |
| [`git-commit`](https://github.com/microsoft/hve-core/blob/main/.github/skills/hve-core/git-commit/SKILL.md) | Explícita | Prepara mensagem ou cria um commit local após confirmar os arquivos a incluir. Use para separar uma correção funcional de mudanças exploratórias. |
| [`git-merge`](https://github.com/microsoft/hve-core/blob/main/.github/skills/hve-core/git-merge/SKILL.md) | Explícita | Guia merge ou rebase, revisão de conflitos e integração. Operações remotas seguem as confirmações do fluxo. |
| [`git-setup`](https://github.com/microsoft/hve-core/blob/main/.github/skills/hve-core/git-setup/SKILL.md) | Explícita | Audita identidade e ferramentas Git e propõe ajustes. Use ao preparar uma máquina para o projeto. |
| [`hve-builder`](https://github.com/microsoft/hve-core/blob/main/.github/skills/hve-core/hve-builder/SKILL.md) | Ambas | Ajuda a criar ou revisar agentes, instruções e skills adaptados ao ambiente. Use para codificar o checklist de evidências da sua equipe. |
| [`pull-request`](https://github.com/microsoft/hve-core/blob/main/.github/skills/hve-core/pull-request/SKILL.md) | Ambas | Prepara, cria ou atualiza PR no GitHub, com verificações e etapas de confirmação. Use para reunir testes, mudança e impacto antes da revisão. |
| [`vally-tests`](https://github.com/microsoft/hve-core/blob/main/.github/skills/hve-core/vally-tests/SKILL.md) | Ambas | Cria testes de conformidade para instruções, skills e agentes. Use para verificar se uma customização se comporta segundo regras declaradas. |

### Instalação

| Skill | Acionamento | Tarefa e aplicação |
|---|---|---|
| [`hve-core-installer`](https://github.com/microsoft/hve-core/blob/main/.github/skills/installer/hve-core-installer/SKILL.md) | Ambas | Orienta escolha de distribuição, instalação e conexões MCP. Use para decidir entre plugin, extensão ou arquivos no projeto. |

### Planejamento, arquitetura e backlog

| Skill | Acionamento | Tarefa e aplicação |
|---|---|---|
| [`adr-author`](https://github.com/microsoft/hve-core/blob/main/.github/skills/project-planning/adr-author/SKILL.md) | Ambas | Registra uma decisão de arquitetura, alternativas e substituição de ADRs. Use para explicar por que um interpolador ou uma fonte de cotação foi adotado. |
| [`architecture-review`](https://github.com/microsoft/hve-core/blob/main/.github/skills/project-planning/architecture-review/SKILL.md) | Interna | Registra evidências, trade-offs e decisões de uma revisão de arquitetura. Use pelo agente System Architecture Reviewer. |
| [`backlog-execute`](https://github.com/microsoft/hve-core/blob/main/.github/skills/project-planning/backlog-execute/SKILL.md) | Ambas | Aplica um plano revisado ou cria itens no tracker confirmado. Use após revisar o handoff e escolher o destino. |
| [`backlog-management`](https://github.com/microsoft/hve-core/blob/main/.github/skills/project-planning/backlog-management/SKILL.md) | Interna | Fornece as convenções compartilhadas para trackers e operações de backlog. Entra nos fluxos para resolver plataforma, formato e nível de autonomia. |
| [`backlog-plan`](https://github.com/microsoft/hve-core/blob/main/.github/skills/project-planning/backlog-plan/SKILL.md) | Ambas | Descobre, tria ou organiza trabalho sem escrever no tracker. Use para levantar as próximas entregas ou preparar uma sprint. |
| [`experiment-design`](https://github.com/microsoft/hve-core/blob/main/.github/skills/project-planning/experiment-design/SKILL.md) | Interna | Enquadra a hipótese e o experimento mínimo com critérios de prontidão. Use pelo Coach para definir se uma intervenção pode ser avaliada. |
| [`functional-planner`](https://github.com/microsoft/hve-core/blob/main/.github/skills/project-planning/functional-planner/SKILL.md) | Ambas | Transforma requisitos de produto em hierarquia de trabalho e handoff validado. Use quando um PRD de painel já define o problema e o escopo. |
| [`gitlab`](https://github.com/microsoft/hve-core/blob/main/.github/skills/project-planning/gitlab/SKILL.md) | Ambas | Gerencia merge requests e pipelines GitLab por um CLI Python. Use quando o repositório do time está no GitLab e há integração autorizada. |
| [`jira`](https://github.com/microsoft/hve-core/blob/main/.github/skills/project-planning/jira/SKILL.md) | Ambas | Consulta e opera issues com JQL, campos e transições de estado. Use quando o tracker é Jira e a operação está confirmada. |
| [`outcome-hypothesis`](https://github.com/microsoft/hve-core/blob/main/.github/skills/project-planning/outcome-hypothesis/SKILL.md) | Ambas | Formula uma hipótese de resultado de negócio verificável com prazo, público e indicadores. Use para testar se a automação reduz tempo até a publicação. |
| [`performance-slo-planner`](https://github.com/microsoft/hve-core/blob/main/.github/skills/project-planning/performance-slo-planner/SKILL.md) | Ambas | Define jornadas, SLOs, orçamento de latência, capacidade e testes. Use para especificar o tempo aceitável de atualização do painel. |
| [`privacy-by-design`](https://github.com/microsoft/hve-core/blob/main/.github/skills/project-planning/privacy-by-design/SKILL.md) | Interna | Fornece princípios de privacidade, retenção e descarte ao fluxo de planejamento. Use ao definir o ciclo de vida de e-mails e metadados. |
| [`privacy-standards`](https://github.com/microsoft/hve-core/blob/main/.github/skills/project-planning/privacy-standards/SKILL.md) | Interna | Mapeia fluxos de dados e referências de avaliação de privacidade. Use pelo planejador para organizar a análise de impacto com os responsáveis. |
| [`proposal-response`](https://github.com/microsoft/hve-core/blob/main/.github/skills/project-planning/proposal-response/SKILL.md) | Ambas | Estrutura respostas a propostas, RFPs e questionários usando fontes autorizadas. Use para preparar documentação de uma solução para revisão interna. |
| [`rai-planner`](https://github.com/microsoft/hve-core/blob/main/.github/skills/project-planning/rai-planner/SKILL.md) | Interna | Orienta captura, classificação de risco, avaliação de impacto e handoff de Responsible AI. Use pelo agente planejador para estruturar a análise de grupos afetados. |
| [`requirements-author`](https://github.com/microsoft/hve-core/blob/main/.github/skills/project-planning/requirements-author/SKILL.md) | Interna | Fornece formatos e etapas de BRD e PRD. Use pelo agente de requisitos para definir negócio, usuário, critérios e handoff. |
| [`security-planning`](https://github.com/microsoft/hve-core/blob/main/.github/skills/project-planning/security-planning/SKILL.md) | Ambas | Estrutura ameaças, controles e mudanças de escopo no plano. Use para revisar uma integração nova com email ou provedor de dados. |

### Responsible AI

| Skill | Acionamento | Tarefa e aplicação |
|---|---|---|
| [`rai-standards`](https://github.com/microsoft/hve-core/blob/main/.github/skills/rai/rai-standards/SKILL.md) | Interna | Oferece ao planejador referências de Responsible AI e taxonomias de risco. Serve de insumo para avaliações e registros de decisões. |

### Análise de causa raiz

| Skill | Acionamento | Tarefa e aplicação |
|---|---|---|
| [`causal-evidence-likelihood`](https://github.com/microsoft/hve-core/blob/main/.github/skills/root-cause-analysis/causal-evidence-likelihood/SKILL.md) | Interna | Estima de forma qualitativa como uma evidência muda uma hipótese no RCA. A faixa elicitada pelo modelo é apoio à discussão e tem calibração limitada. |
| [`root-cause-analysis`](https://github.com/microsoft/hve-core/blob/main/.github/skills/root-cause-analysis/root-cause-analysis/SKILL.md) | Ambas | Investiga causas com hipóteses falsificáveis, testes e evidência rastreável. Use para desvios recorrentes de preço, atraso na ingestão ou falhas de processo. |
| [`statistical-hypothesis-testing`](https://github.com/microsoft/hve-core/blob/main/.github/skills/root-cause-analysis/statistical-hypothesis-testing/SKILL.md) | Interna | Compara taxas ou médias em coortes relevantes ao RCA. Use pelo fluxo para verificar diferenças entre períodos afetados e de referência. |

### Fluxo RPI

| Skill | Acionamento | Tarefa e aplicação |
|---|---|---|
| [`rpi`](https://github.com/microsoft/hve-core/blob/main/.github/skills/rpi/rpi/SKILL.md) | Ambas | Coordena pesquisa, plano, implementação, revisão e follow-up com estado retomável. Use para uma mudança com dependências, critérios e evidências em várias fases. |
| [`rpi-challenger`](https://github.com/microsoft/hve-core/blob/main/.github/skills/rpi/rpi-challenger/SKILL.md) | Ambas | Questiona pressupostos de uma decisão ou plano. Use antes de assumir que uma fonte de preços é equivalente à anterior. |
| [`rpi-implement`](https://github.com/microsoft/hve-core/blob/main/.github/skills/rpi/rpi-implement/SKILL.md) | Ambas | Executa um plano aprovado ou retoma uma fase, atualizando o estado. Use após validar critérios e escopo. |
| [`rpi-plan`](https://github.com/microsoft/hve-core/blob/main/.github/skills/rpi/rpi-plan/SKILL.md) | Ambas | Cria ou revisa um plano com evidência, dependências e critérios verificáveis. Use quando a pesquisa já é suficiente. |
| [`rpi-plan-critique`](https://github.com/microsoft/hve-core/blob/main/.github/skills/rpi/rpi-plan-critique/SKILL.md) | Ambas | Avalia um plano de modo independente e registra pontos frágeis. Use antes de iniciar uma mudança com custo alto de reversão. |
| [`rpi-refine`](https://github.com/microsoft/hve-core/blob/main/.github/skills/rpi/rpi-refine/SKILL.md) | Ambas | Procura simplificações depois da entrega em arquitetura, código, testes ou configuração. Use para identificar trabalho de acabamento. |
| [`rpi-research`](https://github.com/microsoft/hve-core/blob/main/.github/skills/rpi/rpi-research/SKILL.md) | Ambas | Investiga fontes, código e alternativas, produzindo um artefato de pesquisa. Use quando uma dúvida material impede o plano. |
| [`rpi-review`](https://github.com/microsoft/hve-core/blob/main/.github/skills/rpi/rpi-review/SKILL.md) | Ambas | Compara implementação, plano e evidência de validação. Use para definir se os critérios de aceite foram cumpridos. |
| [`rpi-walkthrough`](https://github.com/microsoft/hve-core/blob/main/.github/skills/rpi/rpi-walkthrough/SKILL.md) | Ambas | Explica código, decisões, UI ou evidência com links navegáveis. Use para apresentar o fluxo de cálculo a uma pessoa da mesa. |

### Revisão e planejamento de segurança

| Skill | Acionamento | Tarefa e aplicação |
|---|---|---|
| [`gh-code-scanning`](https://github.com/microsoft/hve-core/blob/main/.github/skills/security/gh-code-scanning/SKILL.md) | Ambas | Consulta alertas do GitHub e agrupa por ferramenta e regra. Use para triagem defensiva de resultados que já existem no repositório. |
| [`incident-response`](https://github.com/microsoft/hve-core/blob/main/.github/skills/security/incident-response/SKILL.md) | Explícita | Organiza triagem, diagnóstico, mitigação e causa raiz de incidentes Azure. Use dentro do processo operacional da equipe. |
| [`mcsb`](https://github.com/microsoft/hve-core/blob/main/.github/skills/security/mcsb/SKILL.md) | Interna | Oferece os domínios de controle e correspondências do benchmark de segurança da Microsoft. Use como referência na revisão de arquitetura em Azure. |
| [`owasp-agentic`](https://github.com/microsoft/hve-core/blob/main/.github/skills/security/owasp-agentic/SKILL.md) | Interna | Oferece referências de riscos em sistemas com agentes. Use no planejador ao revisar limites de ação e uso de ferramentas. |
| [`owasp-cicd`](https://github.com/microsoft/hve-core/blob/main/.github/skills/security/owasp-cicd/SKILL.md) | Interna | Oferece referências de segurança de pipelines. Use para revisar etapas de build, entrega e controle de mudanças. |
| [`owasp-infrastructure`](https://github.com/microsoft/hve-core/blob/main/.github/skills/security/owasp-infrastructure/SKILL.md) | Interna | Oferece referências para revisão de riscos na infraestrutura interna. Entra como material do agente de segurança. |
| [`owasp-llm`](https://github.com/microsoft/hve-core/blob/main/.github/skills/security/owasp-llm/SKILL.md) | Interna | Oferece referências sobre riscos em aplicações com LLM. Use para revisar tratamento de entradas, dados e saídas do classificador. |
| [`owasp-mcp`](https://github.com/microsoft/hve-core/blob/main/.github/skills/security/owasp-mcp/SKILL.md) | Interna | Oferece referências para revisar uso de servidores MCP e limites de confiança. Entra quando o projeto conecta ferramentas externas ao agente. |
| [`owasp-top-10`](https://github.com/microsoft/hve-core/blob/main/.github/skills/security/owasp-top-10/SKILL.md) | Interna | Oferece referências para avaliação defensiva de riscos em aplicações web. Entra na revisão de um painel web. |
| [`risk-register`](https://github.com/microsoft/hve-core/blob/main/.github/skills/security/risk-register/SKILL.md) | Explícita | Produz registro de riscos com probabilidade, impacto, responsáveis e mitigação. Use para tornar a revisão priorizável. |
| [`secure-by-design`](https://github.com/microsoft/hve-core/blob/main/.github/skills/security/secure-by-design/SKILL.md) | Interna | Oferece princípios de segurança na concepção, no desenvolvimento e na implantação. Use como suporte de um planejador ou revisor. |
| [`security-reviewer-formats`](https://github.com/microsoft/hve-core/blob/main/.github/skills/security/security-reviewer-formats/SKILL.md) | Interna | Padroniza os contratos e formatos usados na revisão de segurança e na delegação. Entra como referência do revisor. |
| [`supply-chain-security`](https://github.com/microsoft/hve-core/blob/main/.github/skills/security/supply-chain-security/SKILL.md) | Ambas | Orienta revisão de dependências, procedência e inventários SBOM. Use ao avaliar o ambiente de build ou uma biblioteca nova. |
| [`vex`](https://github.com/microsoft/hve-core/blob/main/.github/skills/security/vex/SKILL.md) | Interna | Fornece formato e processos OpenVEX para registrar aplicabilidade de vulnerabilidades. Use via revisor quando o contexto do software precisa ser documentado. |

### Referências e recursos compartilhados

| Skill | Acionamento | Tarefa e aplicação |
|---|---|---|
| [`backlog-templates`](https://github.com/microsoft/hve-core/blob/main/.github/skills/shared/backlog-templates/SKILL.md) | Ambas | Fornece modelos de itens usados no handoff de planejadores. Use para transformar achados em trabalho com critérios verificáveis. |
| [`disclaimer-language`](https://github.com/microsoft/hve-core/blob/main/.github/skills/shared/disclaimer-language/SKILL.md) | Interna | Padroniza textos de responsabilidade e campos de estado usados por fluxos HVE. É carregada pelos agentes que precisam exibi-los. |
| [`planner-identity`](https://github.com/microsoft/hve-core/blob/main/.github/skills/shared/planner-identity/SKILL.md) | Interna | Fornece estado, retomada, fases e cadência de perguntas comuns aos planejadores. Entra na inicialização e na continuidade desses agentes. |
| [`pr-reference`](https://github.com/microsoft/hve-core/blob/main/.github/skills/shared/pr-reference/SKILL.md) | Ambas | Gera referência estruturada de histórico e diff entre branches. Use quando o agente precisa revisar um conjunto delimitado de mudanças. |
| [`telemetry-foundations`](https://github.com/microsoft/hve-core/blob/main/.github/skills/shared/telemetry-foundations/SKILL.md) | Ambas | Padroniza vocabulário de traces, métricas, logs e dados sensíveis. Use como referência ao instrumentar um pipeline. |
| [`untrusted-content-boundary`](https://github.com/microsoft/hve-core/blob/main/.github/skills/shared/untrusted-content-boundary/SKILL.md) | Interna | Instrui o agente a tratar conteúdo externo como dado. É carregada por agentes que consomem e-mails, issues ou documentos externos. |

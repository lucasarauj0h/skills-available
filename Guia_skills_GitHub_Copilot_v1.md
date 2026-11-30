# Guia de campo das skills no GitHub Copilot

**Para projetos de dados, ML e automação em Tesouraria · Edição de 30/11/2026**

Se a reunião é amanhã e o solicitante ainda discorda da regra de oferta, comece por `/reavaliar-projeto`. Se ele já validou a regra e você quer colocar o protótipo em uso, escolha `/apresentar-projeto`. Se você sabe o que vai mostrar e quer treinar a conversa, abra `/sabatinar-projeto`. O restante deste guia cobre as ferramentas que ajudam a chegar a esses momentos com evidências.

[Escolher pela tarefa](#escolher) · [Entender o acionamento](#acionamento) · [Preparar reuniões](#reunioes) · [Usar os demais projetos](#ferramentas) · [Instalar e conferir](#instalar) · [Medir o ganho](#medir) · [Catálogo Matt Pocock](#matt) · [Catálogo HVE Core](#hve)

<a id="escolher"></a>

## 1. Escolha pela decisão que você precisa tomar

| Situação | Comece por | Saída que permite avançar |
|---|---|---|
| A mesa pede o produto de “melhor custo-benefício”, mas ainda há duas interpretações | Matt Pocock, `/grill-with-docs` | Definição de viabilidade, critério de ordenação e exceções registradas com o vocabulário da área. |
| Você precisa retomar amanhã a investigação de uma diferença de preço | Planning with Files | Plano, evidências já obtidas e ponto de retomada. |
| Você precisa saber quem consome a curva antes de mudar seu formato | Graphify | Caminhos entre produtores e consumidores para conferir no código. |
| Você precisa saber se os e-mails históricos bastam para avaliar a triagem | HVE Core, Data Science and Engineering Coach | Avaliação de viabilidade ou desenho do conjunto de avaliação, conforme a dúvida. |
| A implementação existe e o solicitante mudou um critério | `/reavaliar-projeto` | Pauta que explicita a escolha, quem decide e qual trabalho ela libera. |
| A mesa vai experimentar a solução em videochamada | `/apresentar-projeto` | Roteiro de demonstração com um caso realista, limites, créditos e proposta de primeiro uso. |
| Você quer ouvir a objeção mais provável e responder em voz alta | `/sabatinar-projeto` com pedido de ensaio | Interlocutor simulado, pausa para sua resposta e feedback. |
| A área precisa de uma interface para consultar exceções | Taste Skill | Tela implementada e inspecionada no navegador. |
| O resumo da entrega está genérico ou parece ter sido escrito pelo modelo | Humanizer | Texto editado para o público, com revisão de números, ressalvas e voz. |
| As saídas de testes e comandos Git ocupam muito contexto do agente | RTK | Saída de terminal filtrada e estimativa local do volume poupado. |

<a id="acionamento"></a>

## 2. Onde chamar e o que acontece depois

No VS Code, abra o **Copilot Chat**, digite `/` e escolha o item no menu. Um plugin pode exibir o nome com prefixo, como `/hve-core:rpi-plan`. No Copilot CLI, inicie a sessão interativa com `copilot` e consulte `/skills list`. Um comando de chat como `/apresentar-projeto` vai dentro da conversa. Comandos como `rtk git status` ou `graphify update .` vão no terminal.

| Rótulo usado no guia | Como começa | Exemplo de quando fica de fora |
|---|---|---|
| **Manual** | Você seleciona a skill com `/`. O arquivo declara `disable-model-invocation: true`. | “Tenho uma reunião amanhã” não carrega por seleção automática o comando manual `apresentar-projeto`. |
| **Ambas** | Você pode chamar pelo menu ou o Copilot pode escolhê-la por relevância a partir da descrição. Também pode ser carregada por uma skill que a referencie. | O modelo pode responder a um pedido genérico sem selecionar a skill. |
| **Interna** | Uma skill com `user-invocable: false` fica fora do menu. O agente ou outra skill pode utilizá-la quando a configuração permite. | Digitar o nome procurando um comando visível pode não retornar nada. |
| **Agente** | Você seleciona um papel no seletor de agentes. Ele pode conduzir várias etapas e usar skills diferentes. | Selecionar o Data Science Coach não dispara todos os seus procedimentos de uma vez. |
| **Hook** | Um evento habilitado, como o início da sessão ou uma chamada de ferramenta, executa o script configurado. | Instalar apenas um `SKILL.md` não configura os eventos de uma integração. |
| **Terminal** | O binário roda quando chamado por você, pelo agente ou por uma integração. | Conversar sobre uma curva não executa RTK nem reconstrói um grafo. |

**Isso entra no system prompt?** Para entender o comportamento, pense em três momentos. O ambiente descobre as skills e suas descrições. Quando você ou o modelo seleciona uma delas, o corpo do `SKILL.md` entra no contexto da tarefa. Arquivos de referência e ferramentas podem ser usados em seguida. Regras gerais de repositório, como `.github/copilot-instructions.md`, têm outro alcance. Se as duas opções do quadro estiverem combinadas como `user-invocable: false` e `disable-model-invocation: true`, o VS Code desabilita as duas formas de acionamento.

**Como confirmar o uso.** Abra uma conversa nova no projeto correto. O menu confirma a descoberta da skill. Para verificar uma execução, invoque-a, confira a atividade de ferramentas e os arquivos carregados quando o cliente os exibir. Um texto com o estilo esperado, sozinho, é evidência fraca. Uma instalação pessoal local também pode não estar disponível ao agente remoto do GitHub.

[Documentação de skills no VS Code](https://code.visualstudio.com/docs/agent-customization/agent-skills) · [Skills no Copilot CLI](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/add-skills) · [Hooks do Copilot](https://docs.github.com/en/copilot/reference/hooks-reference)

<a id="reunioes"></a>

## 3. O pacote de reuniões de projeto

Há seis arquivos instaláveis. Três são comandos manuais de entrada. Os outros três guardam os métodos de trabalho compartilhados e também admitem acionamento direto ou por relevância. A organização segue o padrão do Matt Pocock em que um comando curto encaminha a tarefa para uma ou mais skills especializadas. [Pacote completo para Copilot](https://chatgpt.com/library?file_id=libfile_283e6899666481919f277c9741119d71&account_id=personal) · [Estrutura de referência do autor](https://github.com/mattpocock/skills)

| Skill | Acionamento | O que faz e quando usar |
|---|---|---|
| `apresentar-projeto` | Manual | Chama `sabatina-de-projeto` e `demonstracao-de-projeto`. Use para mostrar a entrega a quem vai adotá-la e tornar visíveis as contribuições que levaram ao resultado. |
| `reavaliar-projeto` | Manual | Na preparação, chama `sabatina-de-projeto` e `decisoes-de-reavaliacao`. Ao receber notas para fechamento, usa somente a segunda. Serve para decidir como continuar um projeto em andamento. |
| `sabatinar-projeto` | Manual | Chama `sabatina-de-projeto`. Use para pressionar as premissas de um plano ou ensaiar a conversa nos papéis combinados. |
| `sabatina-de-projeto` | Ambas | Faz perguntas organizadas por dependência. Em ensaio falado, interpreta o participante e aguarda uma resposta por vez. Pode consultar o planejamento quando disponível. |
| `demonstracao-de-projeto` | Ambas | Ajuda a escolher caso, ação na tela, evidência, atribuição de crédito e próximo uso. Pode ser chamada sozinha se a tarefa já estiver bem definida. |
| `decisoes-de-reavaliacao` | Ambas | Identifica o que mudou desde o último combinado e transforma notas em decisões, pendências e ações com situação explícita. |

**Se você disser apenas “me ajude a demonstrar o classificador”**, o Copilot pode escolher `demonstracao-de-projeto` por relevância. Se quer a entrevista seguida do roteiro, digite `/apresentar-projeto`. Se abrir o terminal, fizer um commit ou iniciar uma nova sessão, esses eventos, por si, não iniciam os três comandos manuais.

### Antes de mostrar uma entrega

```text
/apresentar-projeto Tenho cinco minutos por vídeo com a solicitante e meu gestor.
Vou mostrar o classificador de e-mails. A solicitante explicou os casos de dupla
intenção. Eu propus e implementei o encaminhamento. Temos um protótipo testável
e ainda não medimos adoção. Ajude-me a escolher o caso e a fala.
```

A preparação precisa descobrir o que a solicitante faria ao receber aquela mensagem, qual evidência o gestor quer ver e onde a sugestão pede revisão. Depois da confirmação, a saída traz **tempo, fala, ação na tela e pausa para ouvir**, uma cola de até cinco linhas e uma alternativa para o caso de a demonstração falhar. Cinco minutos são a sugestão padrão quando a duração é desconhecida.

**Exemplo de fala, se os fatos acima forem confirmados.** “Você me mostrou que um e-mail pode pedir uma cotação e trazer outra solicitação no mesmo texto. Foi esse caso que usei para construir o encaminhamento que vou abrir agora. Olhando a saída, o que você faria primeiro?” Assim o crédito aparece junto à escolha que ele influenciou. Para encerrar, proponha testar na próxima ocorrência e conferir se a pessoa conseguiu dar o encaminhamento esperado. Uma demonstração bem-sucedida sustenta a capacidade mostrada. Economia de tempo e adoção exigem observação própria.

### Antes e depois de uma reavaliação

```text
/reavaliar-projeto O solicitante disse que a primeira curva da lista nem sempre
gera a oferta mais viável. Temos 20 minutos. Use o plano se estiver disponível.
Prepare as perguntas na ordem em que as respostas permitem decidir.
```

| Ponto a alinhar | Pergunta que você pode fazer | Possível encaminhamento |
|---|---|---|
| Uso e objetivo | “Em qual atendimento recente você teria escolhido a segunda oferta?” | Trazer um caso em que a ordem atual diverge da decisão de Sales. |
| Regra e exceção | “O que descartou a primeira opção nesse caso?” | Registrar o critério que exclui uma oferta e separar esse filtro da ordenação. |
| Evidência e aceite | “Que comparação faria você confiar na próxima versão?” | Escolher exemplos e o resultado esperado antes de alterar a regra. |
| Prioridade e autoridade | “Se priorizarmos esse ajuste, qual outra entrega pode esperar? Quem confirma a troca?” | Encaminhar a escolha a quem controla prioridade e escopo. |
| Execução e retorno | “Quem compara os casos e quando voltamos a olhar o resultado?” | Combinar entrega, responsável, ocasião e evidência de conclusão. |

Depois da chamada, use o mesmo comando com as notas. Exemplo fictício:

```text
/reavaliar-projeto Feche estas notas. A solicitante se comprometeu a enviar
duas mensagens ambíguas até sexta. O gestor cogitou incluir o Teams e ainda
vai avaliar a prioridade.
```

A saída deve distinguir o **envio combinado** das mensagens da **decisão em aberto** sobre o Teams. O teste fica verificável pelo recebimento dos dois exemplos. Se ninguém assumiu a integração nem marcou uma data, registre a prioridade como pendente. Uma sugestão em reunião não autoriza abrir uma tarefa de implementação como se já estivesse aprovada.

### Sabatina de preparação ou ensaio de conversa

| O que você quer praticar | Pedido para copiar | Comportamento esperado |
|---|---|---|
| Testar o raciocínio | `/sabatinar-projeto Questione minha proposta de ordenar as curvas por custo-benefício. Quero chegar à regra que a mesa consegue validar.` | A skill agrupa as escolhas independentes, recomenda caminhos e espera. A pergunta sobre ordenar ofertas vem depois de definir quais são viáveis. |
| Responder a uma objeção | `/sabatinar-projeto Faça o papel de Sales. Questione o que acontece quando o vencimento solicitado muda. Uma intervenção por vez.` | Você responde primeiro. No treino guiado, recebe um ajuste de fala depois da tentativa. |
| Conduzir e ouvir | `/sabatinar-projeto Seja a solicitante. Eu vou abrir a reunião e tentar descobrir o critério de aceite. Guarde o feedback para o fim.` | O interlocutor simulado deixa você começar. No fechamento, avalia o que sua pergunta conseguiu esclarecer. |

**Contexto disponível.** A sabatina pode ler `task_plan.md`, `findings.md` e `progress.md` do projeto pertinente. Se houver planos paralelos, respeita a seleção de `.active_plan`. Essa consulta é de leitura. Sem plano, a preparação segue pelas informações da conversa. As falas simuladas ficam fora do registro de decisões reais.

<a id="ferramentas"></a>

## 4. Ferramentas para construir a evidência que chega à reunião

### Matt Pocock · da ideia à implementação

Use `/grill-me` quando a principal entrega é esclarecer um plano. Use `/grill-with-docs` quando a definição precisa permanecer no repositório como vocabulário ou decisão de domínio. Para uma reunião cujo resultado desejado é um uso concreto, o comando específico é `/apresentar-projeto`. Os dois tipos de sabatina têm perguntas por dependência, mas produzem saídas diferentes.

**Pedido possível.** `/grill-with-docs Precisamos definir o que significa curva utilizável pela mesa. Há cotações antigas e vencimentos sem observação. Registre os conceitos depois de resolvidos.` Quando os conceitos estiverem decididos, `/to-spec` consolida a especificação e `/to-tickets` decompõe as entregas. Confira o tracker configurado antes de pedir publicação. Para um fluxo de desenvolvimento em fases, escolha Matt ou HVE como condutor principal para evitar dois planos paralelos da mesma alteração.

Ganho a observar: quantos tickets voltam por regra mal especificada. A entrevista adiciona trabalho inicial e tende a valer mais quando há interpretações concorrentes. O catálogo completo está no anexo A. [Projeto](https://github.com/mattpocock/skills) · [Dinâmica de entrevista](https://github.com/mattpocock/skills/blob/main/skills/productivity/grilling/SKILL.md)

### Planning with Files · continuidade entre sessões

Use `/planning-with-files` pelo nome disponível no chat para iniciar ou retomar um trabalho com várias etapas. `task_plan.md` guarda as etapas e seu estado. `findings.md` guarda evidências e descobertas. `progress.md` registra execuções, erros e resultados. Exemplo: “Retome a divergência de preço a partir do último teste. Já isolamos o calendário. Confira qual hipótese sobre o horário da cotação continua em aberto.”

O pacote básico disponibiliza o método e os modelos. A integração própria do Copilot pode instalar hooks que recuperam contexto no início da sessão, lembram de atualizar o plano após edições e verificam o encerramento. Os efeitos dependem do evento implementado e das permissões do cliente. Uma chamada de terminal não significa que o plano foi atualizado. Na reunião, vale ler o resultado do teste que realmente alterou a decisão. Em uma edição curta, manter três arquivos pode custar mais tempo do que retomar o assunto pelo próprio diff. [Projeto](https://github.com/othmanadi/planning-with-files) · [Integração do Copilot](https://github.com/OthmanAdi/planning-with-files/blob/master/docs/copilot.md)

### HVE Core · investigação e entrega com critérios verificáveis

Para levar uma rotina de curvas do notebook a um módulo, selecione **RPI Agent** e peça: “Investigue os dados e os testes de referência. Proponha como validar equivalência por vencimento antes de mover a implementação.” O fluxo organiza pesquisa, plano, implementação e revisão. A pesquisa pode mostrar diferenças em calendário, fontes ou convenções de preço. O plano define quais diferenças seriam aceitáveis e como testá-las. O ganho a observar é se outra pessoa consegue verificar a entrega com a evidência registrada.

Para um problema de dados, selecione **Data Science and Engineering Coach**. Várias skills que ele usa são internas. Peça o trabalho no chat do agente:

| Dúvida | Pedido útil | Saída esperada |
|---|---|---|
| Há dados para avaliar e-mails raros? | “Verifique se o histórico rotulado cobre dupla intenção e escalonamento.” | Estudo de viabilidade com lacunas e alternativas de coleta. |
| Qual modelo classifica melhor? | “Compare um baseline e o candidato com separação temporal. Mostre erros por classe.” | Protocolo de experimento e registro das condições de comparação. |
| O agente toma a ação certa? | “Desenhe casos com ação esperada, inclusive quando encaminhar para revisão humana.” | Conjunto de avaliação com casos difíceis e critérios de acerto. |
| De onde veio uma recomendação? | “Relacione cotação, instrumento, curva e decisão da tela.” | Catálogo de fontes e relações para conferir rastreabilidade. |

O seletor de agente é a entrada quando você deseja a condução completa. Uma skill invocável, como `rpi-review`, pode ser chamada isoladamente pelo nome que o plugin exibe. O anexo B discrimina os componentes por família e acionamento. [HVE Core](https://github.com/microsoft/hve-core) · [Fluxo RPI](https://github.com/microsoft/hve-core/tree/main/docs/rpi)

### Graphify · localizar relações no repositório

Construa o mapa do projeto com `/graphify .` na integração instalada. Com o índice disponível, use no shell `graphify query "Quais consumidores dependem da curva?"` ou `graphify path "CurvaFutura" "PainelDeCenarios"`, substituindo os nomes pelos do seu projeto. O agente pode usar as relações encontradas para selecionar os arquivos que merecem inspeção. Quando os arquivos mudarem, `graphify update .` atualiza o mapa. Observação contínua e hooks exigem configuração própria.

Use antes de alterar um contrato consumido por várias rotinas. Para localizar uma função conhecida em um único arquivo, uma busca direta costuma bastar. Confira caminhos e linhas antes de tratar uma aresta inferida como dependência real. A extração estrutural e a interpretação semântica de documentos têm custos e requisitos distintos. [Graphify e opções por ambiente](https://github.com/Graphify-Labs/graphify)

### Taste Skill · transformar uma decisão em interface

No chat, chame `/design-taste-frontend` ou descreva uma tarefa de interface para permitir seleção por relevância. Exemplo: “Crie uma tela em que Sales compare alternativas por vencimento, veja por que uma foi desclassificada e consiga voltar à fonte. Preserve a densidade da tabela e verifique o resultado em tela pequena.” A skill orienta direção visual, implementação e inspeção no navegador. Os scripts publicados dependem de Node 22+ e Chrome, Edge ou Chromium.

Em um painel interno, deixe claro qual decisão precisa caber na tela. Uma página visualmente coerente ainda pode esconder a coluna que a mesa usa para descartar uma oferta. Verifique se um usuário encontra essa informação. Em tarefas de modelagem sem interface, esse procedimento acrescenta pouco. [Taste Skill](https://github.com/Leonxlnx/taste-skill)

### Humanizer · editar uma mensagem que já tem conteúdo

Chame `/humanizer` com o rascunho ou caminho do arquivo. A descrição também permite seleção por relevância em pedidos de revisão de prosa. Exemplo: “Revise esta mensagem para o solicitante. Preserve as duas exceções, o prazo que ele aceitou e o fato de que o piloto ainda não mediu ganho. Use o primeiro parágrafo como amostra da minha voz.”

Use após confirmar o conteúdo da ata ou do e-mail. A saída é uma revisão editorial. Se estiver faltando uma decisão, volte a `/reavaliar-projeto` para identificá-la. O tempo de revisão e as correções de sentido que você ainda precisa fazer são medidas melhores aqui que o comprimento do texto. [Humanizer](https://github.com/blader/humanizer/blob/main/SKILL.md)

### RTK · reduzir a saída de comandos recebida pelo agente

RTK é um executável em Rust. Por exemplo, `rtk git status` e `rtk cargo test` passam por filtros que compactam a saída. O binário também pode ser interposto nas execuções compatíveis do agente por um hook habilitado. A conversa, a escrita de uma ata e a inferência do modelo seguem seus próprios caminhos. O ganho procurado é receber menos texto repetitivo de terminal. **Seu classificador em Python continua sendo executado em Python.**

Use `rtk gain` ou `rtk gain --history` para ver a estimativa registrada localmente. Verifique se mensagens de falha ainda permitem diagnosticar o problema. Para investigar um log que exige a saída integral, execute o comando original pelo caminho que preserve essa saída. A estimativa do RTK e o consumo de créditos do Copilot são medidas distintas. [RTK e integração por agente](https://github.com/rtk-ai/rtk)

<a id="instalar"></a>

## 5. Instalação e conferência no ambiente certo

**Pacote de reuniões.** Baixe o pacote e extraia na raiz do repositório. O arquivo já contém `.github/skills/` e as seis pastas. A extração substitui as versões anteriores dos seis arquivos de mesmo caminho. Para conferir o conteúdo e instalar a partir da raiz do projeto, ajuste o caminho do download:

```bash
tar -tzf ~/Downloads/skills-de-projeto-copilot.tar.gz
tar -xzf ~/Downloads/skills-de-projeto-copilot.tar.gz
```

Abra um novo chat nesse repositório e procure `/reavaliar-projeto`. Faça um teste pequeno com notas fictícias e confira se o agente separou o que alguém aceitou daquilo que foi apenas sugerido. Se só o comando externo estiver presente, confira se as pastas das skills referenciadas foram extraídas ao lado dele. [Baixar pacote](https://chatgpt.com/library?file_id=libfile_283e6899666481919f277c9741119d71&account_id=personal)

| Projeto | Uma rota de instalação ou integração | Como conferir |
|---|---|---|
| Matt Pocock | No shell, execute `copilot plugin marketplace add mattpocock/skills` e depois `copilot plugin install mattpocock-skills@mattpocock`. | Localize `grill-me` no menu. Para adotar tracker e documentação do pacote, use `setup-matt-pocock-skills`. |
| HVE Core | `copilot plugin marketplace add microsoft/hve-core` e depois `copilot plugin install hve-core@hve-core`. | Abra o seletor de agentes e procure o RPI Agent ou o Coach. Confirme o prefixo das skills no próprio menu. |
| Planning with Files | `npx skills add OthmanAdi/planning-with-files --skill planning-with-files -a github-copilot -g`. Para hooks, siga também a integração do Copilot no projeto. | Confira a skill e, separadamente, a configuração de eventos ativa no repositório. |
| Humanizer | `npx skills add blader/humanizer --skill humanizer -a github-copilot -g`. | Peça uma revisão curta com número, prazo e ressalva e confira os três após a edição. |
| Taste Skill | `npx skills add Leonxlnx/taste-skill --skill design-taste-frontend -a github-copilot -g`. | Confira o nome no chat e se as verificações de navegador conseguem rodar no projeto. |
| Graphify | `uv tool install graphifyy`. Para VS Code, `graphify vscode install`. Para Copilot CLI, `graphify install --platform copilot`. | Confirme a integração do ambiente em que vai usar o grafo e teste uma relação com arquivo conhecido. |
| RTK | Instale o executável do projeto `rtk-ai/rtk`. Para o hook do Copilot, a rota publicada é `rtk init -g --copilot`. | Compare uma execução explícita pelo RTK e o histórico após uma chamada do agente. |

Nos comandos de `npx skills`, `-g` escolhe o escopo pessoal. No pacote de reuniões acima, o escopo é o repositório em que você extrai os arquivos. A disponibilidade no ambiente corporativo depende do cliente, das ferramentas e das configurações permitidas pela organização.

<a id="medir"></a>

## 6. Avalie o resultado no trabalho

Escolha uma classe de tarefa por vez. Compare casos de dificuldade próxima, anote modelo e contexto inicial e inclua o tempo que você gastou corrigindo ou revisando a saída. Uma sessão mais longa pode valer a pena se evitar outra reunião ou destravar um uso real.

| Tarefa | O que observar |
|---|---|
| Demonstração | Tempo de preparação e de reunião. O solicitante executou o primeiro uso combinado? Qual foi a dificuldade? |
| Reavaliação | Quais decisões ficaram em aberto? Quantas ações combinadas saíram com responsável e critério de conclusão? Alguma precisou ser renegociada por ambiguidade? |
| Ensaio | Qual objeção você conseguiu responder com evidência depois do treino? A fala coube no tempo? |
| Implementação e QA | Tempo até o aceite, retrabalho por requisito e falhas detectadas antes da entrega. |
| Consumo | Registre o consumo disponível no produto e a estimativa local do RTK em campos distintos. Se várias skills participaram da mesma sessão, atribua o consumo à sessão e registre os componentes usados. |

**Como ler os benchmarks publicados.** No teste do Graphify com seis perguntas sobre ERPNext, a cobertura de fatos foi de 82,0% com a ferramenta e 70,8% com busca e leitura. A métrica ali é cobertura. No teste interno do Planning with Files, a retomada levou em média 5,0 turnos com o método e 13,3 no comparador. Essa medição usou uma versão anterior da recuperação de contexto. Para o seu piloto, use essas observações para escolher o que medir: cobertura de dependências no primeiro caso, esforço de retomada no segundo. [Benchmark do Graphify](https://github.com/Graphify-Labs/graphify) · [Benchmark do Planning with Files](https://github.com/OthmanAdi/planning-with-files)

O formulário para repetir o piloto, registrar créditos e consolidar indicadores está em [Avaliação de produtividade das skills no Copilot](https://chatgpt.com/library?file_id=libfile_658fa1ac4ae081918a93dc828464184a&account_id=personal).

<a id="matt"></a>

## Anexo A. As 27 skills de Matt Pocock por finalidade

Procure o nome no menu do plugin. Para **Manual**, selecione o comando antes de digitar o pedido. Para **Ambas**, você também pode descrever a tarefa e deixar o agente avaliar a relevância. Use os pedidos abaixo como ponto de partida. [Catálogo do autor](https://github.com/mattpocock/skills#reference)

| O que você quer fazer | Skill | Acionamento | Exemplo de uso |
|---|---|---|---|
| Escolher um fluxo | `ask-matt` | Manual | “Tenho um protótipo e dúvidas de domínio. Por qual skill faz sentido começar?” |
| Preparar o repositório | `setup-matt-pocock-skills` | Manual | Defina onde ficam tickets, glossário e registros de decisão antes de começar o trabalho dividido em issues. |
| Testar uma ideia | `grill-me` | Manual | “Que suposições sustentam o encaminhamento automático de e-mails de baixa confiança?” |
| Fixar decisões de domínio | `grill-with-docs` | Manual | Investigue o significado de cotação válida e registre a definição no projeto à medida que houver acordo. |
| Aprofundar decisões | `grilling` | Ambas | Entreviste sobre as escolhas independentes agora e adie a regra de ordenação até decidir o filtro de viabilidade. |
| Resolver ambiguidade | `domain-modeling` | Ambas | Teste se “preço de referência” e “preço ofertável” designam o mesmo conceito no fluxo da mesa. |
| Obter respostas de outra pessoa | `to-questionnaire` | Manual | Prepare as perguntas que só o solicitante pode responder sobre vencimentos aceitos. |
| Comparar alternativas | `prototype` | Ambas | Mostre duas maneiras de tratar mensagens de dupla intenção antes de integrar uma delas. |
| Buscar evidência | `research` | Ambas | Investigue fontes primárias sobre uma convenção de calendário e registre fundamento e limitações. |
| Destravar um projeto longo | `wayfinder` | Manual | Organize as decisões ainda dependentes em tickets, como fonte, cobertura e política de exceção. |
| Consolidar o acordo | `to-spec` | Manual | Transforme a conversa já resolvida em especificação para o tracker selecionado. |
| Planejar entregas | `to-tickets` | Manual | Divida a especificação em incrementos que alguém consiga validar de ponta a ponta. |
| Triar o trabalho | `triage` | Manual | Avalie quais ocorrências relatadas já têm evidência suficiente para virar trabalho de implementação. |
| Executar um item | `implement` | Manual | Entregue o ticket de validação de data-base com os testes previstos. |
| Coordenar uma especificação | `implement-spec` | Manual | Implemente a especificação em uma branch de integração, respeitando dependências entre itens. |
| Formalizar comportamento | `tdd` | Ambas | Construa um teste pequeno para a regra de feriado e implemente o necessário para satisfazê-lo. |
| Explicar uma divergência | `diagnosing-bugs` | Ambas | Isole o menor caso em que o resultado do notebook diverge do módulo. |
| Desenhar interfaces | `codebase-design` | Ambas | Separe a fonte de cotações do cálculo e proponha uma interface testável para a troca de provedor. |
| Escolher uma refatoração | `improve-codebase-architecture` | Manual | Localize onde uma mudança de calendário se espalha e apresente os candidatos a reorganização. |
| Revisar o diff | `code-review` | Ambas | Confira aderência ao critério de aceite e efeitos sobre outros consumidores da curva. |
| Comunicar uma mudança | `pr` | Ambas | Prepare um resumo com o antes, o depois, o teste realizado e o impacto de reverter. |
| Guiar etapas humanas | `wizard` | Ambas | Crie uma sequência interativa para a configuração que exige ação de um operador. |
| Transferir contexto | `handoff` | Manual | Prepare o próximo agente para retomar a investigação e aponte para as evidências existentes. |
| Aprender com continuidade | `teach` | Manual | Monte uma sequência de exercícios sobre avaliação temporal, com registro do progresso. |
| Esclarecer uma explicação | `wait-what` | Manual | Refaça a explicação usando um exemplo simples em que o ranking muda com o vencimento. |
| Escrever instruções | `writing-for-agents` | Ambas | Organize as instruções do repositório para que o agente encontre os testes e as definições de negócio. |
| Aprender com a sessão | `retro` | Manual | Identifique qual regra ausente levou o agente a repetir uma investigação já concluída. |

<a id="hve"></a>

## Anexo B. As 95 skills do Microsoft HVE Core

Inventário de referência do manifesto **3.2.2**. O nome de cada item leva às instruções de origem. Os exemplos são pedidos que você pode adaptar. Para uma skill **Interna**, faça o pedido ao agente da família. Quando houver plugins com comandos homônimos, como `code-review`, selecione o prefixo do pacote pretendido. [Manifesto do plugin](https://github.com/microsoft/hve-core/blob/main/plugin.json) · [Referência do HVE](https://microsoft.github.io/hve-core/docs/reference/skills/)

### Ciência e engenharia de dados

| Skill | Acionamento | Quando usar e o que pedir |
|---|---|---|
| [`analysis-authoring`](https://github.com/microsoft/hve-core/blob/main/.github/skills/data-science-engineering/analysis-authoring/SKILL.md) | Interna | Organize um notebook que permita investigar por que o erro cresce em certos vencimentos. |
| [`data-catalog`](https://github.com/microsoft/hve-core/blob/main/.github/skills/data-science-engineering/data-catalog/SKILL.md) | Interna | Documente a origem da cotação, a transformação aplicada e quem consome o resultado. |
| [`data-science-engineering-foundation`](https://github.com/microsoft/hve-core/blob/main/.github/skills/data-science-engineering/data-science-engineering-foundation/SKILL.md) | Interna | Retome pelo Coach o trabalho de dados e verifique em qual etapa ficou. |
| [`dataops`](https://github.com/microsoft/hve-core/blob/main/.github/skills/data-science-engineering/dataops/SKILL.md) | Interna | Defina checagens de esquema, duplicatas e datas fora da janela na ingestão. |
| [`evaluation-design`](https://github.com/microsoft/hve-core/blob/main/.github/skills/data-science-engineering/evaluation-design/SKILL.md) | Interna | Monte casos para avaliar se o agente encaminha a mensagem à pessoa certa. |
| [`feasibility`](https://github.com/microsoft/hve-core/blob/main/.github/skills/data-science-engineering/feasibility/SKILL.md) | Interna | Avalie se há rótulos suficientes para estimar o erro na categoria mais rara. |
| [`ml-experimentation`](https://github.com/microsoft/hve-core/blob/main/.github/skills/data-science-engineering/ml-experimentation/SKILL.md) | Interna | Compare baseline e candidato registrando corte temporal, dados, parâmetros e métrica. |
| [`synth-data-generate`](https://github.com/microsoft/hve-core/blob/main/.github/skills/data-science-engineering/synth-data-generate/SKILL.md) | Manual | Após a preparação do DataOps, gere exemplos fictícios da classe rara e confira a distribuição. |

### Fluxo RPI

| Skill | Acionamento | Quando usar e o que pedir |
|---|---|---|
| [`rpi`](https://github.com/microsoft/hve-core/blob/main/.github/skills/rpi/rpi/SKILL.md) | Ambas | Conduza a migração da pesquisa à revisão final e mantenha o estado entre etapas. |
| [`rpi-challenger`](https://github.com/microsoft/hve-core/blob/main/.github/skills/rpi/rpi-challenger/SKILL.md) | Ambas | Questione quais evidências justificam tratar dois provedores de cotação como equivalentes. |
| [`rpi-implement`](https://github.com/microsoft/hve-core/blob/main/.github/skills/rpi/rpi-implement/SKILL.md) | Ambas | Execute a fase aprovada e registre os desvios que exigiram decisão. |
| [`rpi-plan`](https://github.com/microsoft/hve-core/blob/main/.github/skills/rpi/rpi-plan/SKILL.md) | Ambas | Converta a pesquisa em passos com dependências e critérios verificáveis. |
| [`rpi-plan-critique`](https://github.com/microsoft/hve-core/blob/main/.github/skills/rpi/rpi-plan-critique/SKILL.md) | Ambas | Procure lacunas no plano de migração antes de mexer no cálculo. |
| [`rpi-refine`](https://github.com/microsoft/hve-core/blob/main/.github/skills/rpi/rpi-refine/SKILL.md) | Ambas | Identifique uma simplificação da entrega que reduza manutenção sem mudar o resultado. |
| [`rpi-research`](https://github.com/microsoft/hve-core/blob/main/.github/skills/rpi/rpi-research/SKILL.md) | Ambas | Investigue no código e nas referências por que surgiram diferenças nos vencimentos. |
| [`rpi-review`](https://github.com/microsoft/hve-core/blob/main/.github/skills/rpi/rpi-review/SKILL.md) | Ambas | Compare a entrega com o plano e as evidências de validação. |
| [`rpi-walkthrough`](https://github.com/microsoft/hve-core/blob/main/.github/skills/rpi/rpi-walkthrough/SKILL.md) | Ambas | Explique como a implementação chega ao resultado, apontando para os artefatos correspondentes. |

### Planejamento, arquitetura e backlog

| Skill | Acionamento | Quando usar e o que pedir |
|---|---|---|
| [`adr-author`](https://github.com/microsoft/hve-core/blob/main/.github/skills/project-planning/adr-author/SKILL.md) | Ambas | Documente por que uma convenção de interpolação foi aceita e quais alternativas foram avaliadas. |
| [`architecture-review`](https://github.com/microsoft/hve-core/blob/main/.github/skills/project-planning/architecture-review/SKILL.md) | Interna | Consolide pelo revisor os riscos e escolhas da arquitetura de ingestão. |
| [`backlog-execute`](https://github.com/microsoft/hve-core/blob/main/.github/skills/project-planning/backlog-execute/SKILL.md) | Ambas | Aplique no tracker escolhido o plano de backlog já revisado. |
| [`backlog-management`](https://github.com/microsoft/hve-core/blob/main/.github/skills/project-planning/backlog-management/SKILL.md) | Interna | Faça o agente usar as convenções de estado e de destino do tracker da equipe. |
| [`backlog-plan`](https://github.com/microsoft/hve-core/blob/main/.github/skills/project-planning/backlog-plan/SKILL.md) | Ambas | Organize o trabalho pendente e proponha uma sequência antes de criar itens no tracker. |
| [`experiment-design`](https://github.com/microsoft/hve-core/blob/main/.github/skills/project-planning/experiment-design/SKILL.md) | Interna | Defina a intervenção mínima que permite testar se a lista de oportunidades muda uma decisão. |
| [`functional-planner`](https://github.com/microsoft/hve-core/blob/main/.github/skills/project-planning/functional-planner/SKILL.md) | Ambas | Converta os requisitos aprovados de um painel em trabalho que as equipes possam assumir. |
| [`gitlab`](https://github.com/microsoft/hve-core/blob/main/.github/skills/project-planning/gitlab/SKILL.md) | Ambas | Consulte o estado de um pipeline ou merge request no projeto GitLab autorizado. |
| [`jira`](https://github.com/microsoft/hve-core/blob/main/.github/skills/project-planning/jira/SKILL.md) | Ambas | Localize pelo JQL os itens da entrega ainda aguardando validação da mesa. |
| [`outcome-hypothesis`](https://github.com/microsoft/hve-core/blob/main/.github/skills/project-planning/outcome-hypothesis/SKILL.md) | Ambas | Formule a hipótese de uso do classificador com população, prazo e indicador observável. |
| [`performance-slo-planner`](https://github.com/microsoft/hve-core/blob/main/.github/skills/project-planning/performance-slo-planner/SKILL.md) | Ambas | Defina objetivo de latência para uma consulta e como medir o cumprimento ao longo do tempo. |
| [`privacy-by-design`](https://github.com/microsoft/hve-core/blob/main/.github/skills/project-planning/privacy-by-design/SKILL.md) | Interna | Mapeie dados pessoais do e-mail e decida que partes a interface precisa exibir. |
| [`privacy-standards`](https://github.com/microsoft/hve-core/blob/main/.github/skills/project-planning/privacy-standards/SKILL.md) | Interna | Consulte pelo fluxo as referências de privacidade aplicáveis ao desenho. |
| [`proposal-response`](https://github.com/microsoft/hve-core/blob/main/.github/skills/project-planning/proposal-response/SKILL.md) | Ambas | Organize a resposta à solicitação com escopo, evidências e pontos que dependem do cliente. |
| [`rai-planner`](https://github.com/microsoft/hve-core/blob/main/.github/skills/project-planning/rai-planner/SKILL.md) | Interna | Registre grupos afetados, riscos e avaliações necessárias ao uso de uma recomendação automatizada. |
| [`requirements-author`](https://github.com/microsoft/hve-core/blob/main/.github/skills/project-planning/requirements-author/SKILL.md) | Interna | Formalize pelo agente os requisitos do solicitante e os critérios de aceite. |
| [`security-planning`](https://github.com/microsoft/hve-core/blob/main/.github/skills/project-planning/security-planning/SKILL.md) | Ambas | Planeje controles defensivos para a integração com a caixa de e-mail. |

### Design Thinking e UX

| Skill | Acionamento | Quando usar e o que pedir |
|---|---|---|
| [`demo-setup`](https://github.com/microsoft/hve-core/blob/main/.github/skills/design-thinking/demo-setup/SKILL.md) | Ambas | Prepare uma sessão de descoberta com protótipo e persona simulada. |
| [`dt-coaching-foundation`](https://github.com/microsoft/hve-core/blob/main/.github/skills/design-thinking/dt-coaching-foundation/SKILL.md) | Interna | Use a facilitação do Coach para conduzir o time da observação do usuário à hipótese. |
| [`dt-curriculum`](https://github.com/microsoft/hve-core/blob/main/.github/skills/design-thinking/dt-curriculum/SKILL.md) | Interna | Peça ao Coach o módulo de Design Thinking adequado à próxima oficina. |
| [`dt-figma-export`](https://github.com/microsoft/hve-core/blob/main/.github/skills/design-thinking/dt-figma-export/SKILL.md) | Ambas | Leve os artefatos de uma oficina para FigJam com a integração configurada. |
| [`dt-methods`](https://github.com/microsoft/hve-core/blob/main/.github/skills/design-thinking/dt-methods/SKILL.md) | Interna | Selecione pelo Coach um método para descobrir por que Sales abandona uma tela. |
| [`dt-rpi-integration`](https://github.com/microsoft/hve-core/blob/main/.github/skills/design-thinking/dt-rpi-integration/SKILL.md) | Interna | Passe a evidência de uma oficina para a pesquisa e o plano de engenharia. |
| [`ux-artifacts`](https://github.com/microsoft/hve-core/blob/main/.github/skills/design-thinking/ux-artifacts/SKILL.md) | Ambas | Mapeie a jornada entre receber um lead e decidir abordá-lo. |
| [`ux-coaching`](https://github.com/microsoft/hve-core/blob/main/.github/skills/design-thinking/ux-coaching/SKILL.md) | Ambas | Conduza uma crítica da tela e identifique o que impede a próxima ação. |

### Relatórios de acompanhamento

| Skill | Acionamento | Quando usar e o que pedir |
|---|---|---|
| [`engagement-report-conventions`](https://github.com/microsoft/hve-core/blob/main/.github/skills/engagement-reporting/engagement-report-conventions/SKILL.md) | Interna | Aplique o vocabulário e a convenção de evidências ao relatório periódico. |
| [`engagement-report-council-critique`](https://github.com/microsoft/hve-core/blob/main/.github/skills/engagement-reporting/engagement-report-council-critique/SKILL.md) | Manual | Questione de forma independente quais afirmações do relatório são sustentadas pelos registros. |
| [`engagement-reporting`](https://github.com/microsoft/hve-core/blob/main/.github/skills/engagement-reporting/engagement-reporting/SKILL.md) | Ambas | Prepare o resumo do período com entregas, pendências e evidências das fontes disponíveis. |

### Análise de causa raiz

| Skill | Acionamento | Quando usar e o que pedir |
|---|---|---|
| [`causal-evidence-likelihood`](https://github.com/microsoft/hve-core/blob/main/.github/skills/root-cause-analysis/causal-evidence-likelihood/SKILL.md) | Interna | Explicite como uma observação muda a plausibilidade de cada causa investigada. |
| [`root-cause-analysis`](https://github.com/microsoft/hve-core/blob/main/.github/skills/root-cause-analysis/root-cause-analysis/SKILL.md) | Ambas | Investigue se a divergência entre curvas vem da fonte, do calendário ou da transformação. |
| [`statistical-hypothesis-testing`](https://github.com/microsoft/hve-core/blob/main/.github/skills/root-cause-analysis/statistical-hypothesis-testing/SKILL.md) | Interna | Compare no RCA as taxas de falha em períodos de referência e afetados. |

### Padrões de código

| Skill | Acionamento | Quando usar e o que pedir |
|---|---|---|
| [`code-review`](https://github.com/microsoft/hve-core/blob/main/.github/skills/coding-standards/code-review/SKILL.md) | Ambas | Revise o diff da importação de curvas e procure efeitos em consumidores antigos. |
| [`hve-artifact-authoring`](https://github.com/microsoft/hve-core/blob/main/.github/skills/coding-standards/hve-artifact-authoring/SKILL.md) | Ambas | Confira uma skill proposta contra as convenções de autoria do HVE. |
| [`python-foundational`](https://github.com/microsoft/hve-core/blob/main/.github/skills/coding-standards/python-foundational/SKILL.md) | Interna | Aplique as convenções Python do projeto ao extrair o cálculo de um notebook. |

### Operações de desenvolvimento e customização

| Skill | Acionamento | Quando usar e o que pedir |
|---|---|---|
| [`architecture-diagrams`](https://github.com/microsoft/hve-core/blob/main/.github/skills/hve-core/architecture-diagrams/SKILL.md) | Ambas | Desenhe as relações entre ingestão, tabela de referência e consumidores. |
| [`c4-architecture`](https://github.com/microsoft/hve-core/blob/main/.github/skills/hve-core/c4-architecture/SKILL.md) | Ambas | Mostre a visão de contexto para o solicitante e a de componentes para engenharia. |
| [`documentation`](https://github.com/microsoft/hve-core/blob/main/.github/skills/hve-core/documentation/SKILL.md) | Ambas | Compare o guia de operação com o comportamento efetivo e corrija a divergência. |
| [`git-commit`](https://github.com/microsoft/hve-core/blob/main/.github/skills/hve-core/git-commit/SKILL.md) | Manual | Prepare um commit local limitado aos arquivos da regra validada. |
| [`git-merge`](https://github.com/microsoft/hve-core/blob/main/.github/skills/hve-core/git-merge/SKILL.md) | Manual | Oriente a integração das mudanças e a resolução dos conflitos da branch. |
| [`git-setup`](https://github.com/microsoft/hve-core/blob/main/.github/skills/hve-core/git-setup/SKILL.md) | Manual | Confira a identidade e a configuração do Git antes de iniciar o trabalho. |
| [`hve-builder`](https://github.com/microsoft/hve-core/blob/main/.github/skills/hve-core/hve-builder/SKILL.md) | Ambas | Crie uma customização que peça evidência antes de declarar um piloto concluído. |
| [`pull-request`](https://github.com/microsoft/hve-core/blob/main/.github/skills/hve-core/pull-request/SKILL.md) | Ambas | Prepare a descrição do PR com os dados de referência usados nos testes. |
| [`vally-tests`](https://github.com/microsoft/hve-core/blob/main/.github/skills/hve-core/vally-tests/SKILL.md) | Ambas | Crie verificações para saber se as instruções personalizadas cumprem seu contrato. |

### Acessibilidade

| Skill | Acionamento | Quando usar e o que pedir |
|---|---|---|
| [`accessibility`](https://github.com/microsoft/hve-core/blob/main/.github/skills/accessibility/accessibility/SKILL.md) | Interna | Avalie a navegação por teclado e a leitura do estado de erro na tabela de exceções. |
| [`accessibility-coverage-matrix`](https://github.com/microsoft/hve-core/blob/main/.github/skills/accessibility/accessibility-coverage-matrix/SKILL.md) | Manual | Relacione cada fluxo do painel ao critério de acessibilidade e à evidência já coletada. |

### Responsible AI

| Skill | Acionamento | Quando usar e o que pedir |
|---|---|---|
| [`rai-standards`](https://github.com/microsoft/hve-core/blob/main/.github/skills/rai/rai-standards/SKILL.md) | Interna | Consulte as taxonomias de IA responsável usadas pelo planejador para classificar um risco. |

### Revisão e planejamento de segurança

| Skill | Acionamento | Quando usar e o que pedir |
|---|---|---|
| [`gh-code-scanning`](https://github.com/microsoft/hve-core/blob/main/.github/skills/security/gh-code-scanning/SKILL.md) | Ambas | Faça a triagem defensiva dos alertas existentes, agrupados por regra e ferramenta. |
| [`incident-response`](https://github.com/microsoft/hve-core/blob/main/.github/skills/security/incident-response/SKILL.md) | Manual | Organize diagnóstico, mitigação e acompanhamento do incidente Azure sob responsabilidade da equipe. |
| [`mcsb`](https://github.com/microsoft/hve-core/blob/main/.github/skills/security/mcsb/SKILL.md) | Interna | Relacione os controles Azure avaliados aos domínios do benchmark da Microsoft. |
| [`owasp-agentic`](https://github.com/microsoft/hve-core/blob/main/.github/skills/security/owasp-agentic/SKILL.md) | Interna | Examine limites de ação e permissões no desenho de um agente. |
| [`owasp-cicd`](https://github.com/microsoft/hve-core/blob/main/.github/skills/security/owasp-cicd/SKILL.md) | Interna | Revise os controles de build e implantação do pipeline. |
| [`owasp-infrastructure`](https://github.com/microsoft/hve-core/blob/main/.github/skills/security/owasp-infrastructure/SKILL.md) | Interna | Liste os controles de infraestrutura que precisam de evidência na revisão. |
| [`owasp-llm`](https://github.com/microsoft/hve-core/blob/main/.github/skills/security/owasp-llm/SKILL.md) | Interna | Revise como a aplicação trata entradas, saídas e dados enviados ao modelo. |
| [`owasp-mcp`](https://github.com/microsoft/hve-core/blob/main/.github/skills/security/owasp-mcp/SKILL.md) | Interna | Confira as fronteiras de confiança e o escopo de acesso dos servidores MCP conectados. |
| [`owasp-top-10`](https://github.com/microsoft/hve-core/blob/main/.github/skills/security/owasp-top-10/SKILL.md) | Interna | Apoie a revisão defensiva dos controles de uma aplicação web interna. |
| [`risk-register`](https://github.com/microsoft/hve-core/blob/main/.github/skills/security/risk-register/SKILL.md) | Manual | Registre risco, impacto, mitigação e responsável para acompanhar a revisão. |
| [`secure-by-design`](https://github.com/microsoft/hve-core/blob/main/.github/skills/security/secure-by-design/SKILL.md) | Interna | Aplique princípios de segurança durante o desenho de uma nova integração. |
| [`security-reviewer-formats`](https://github.com/microsoft/hve-core/blob/main/.github/skills/security/security-reviewer-formats/SKILL.md) | Interna | Padronize como os achados do revisor são apresentados ao responsável. |
| [`supply-chain-security`](https://github.com/microsoft/hve-core/blob/main/.github/skills/security/supply-chain-security/SKILL.md) | Ambas | Confira dependências, procedência e inventário de componentes do projeto. |
| [`vex`](https://github.com/microsoft/hve-core/blob/main/.github/skills/security/vex/SKILL.md) | Interna | Documente a aplicabilidade de um alerta conhecido ao componente distribuído. |

### Experimentais, mídia e instrumentação

| Skill | Acionamento | Quando usar e o que pedir |
|---|---|---|
| [`caveman`](https://github.com/microsoft/hve-core/blob/main/.github/skills/experimental/caveman/SKILL.md) | Manual | Encurte uma resposta técnica de rotina quando a equipe só precisa do resultado operacional. |
| [`copilot-otel-metrics`](https://github.com/microsoft/hve-core/blob/main/.github/skills/experimental/copilot-otel-metrics/SKILL.md) | Manual | Organize a captura OpenTelemetry para acompanhar o uso do Copilot no ambiente configurado. |
| [`cspell-config`](https://github.com/microsoft/hve-core/blob/main/.github/skills/experimental/cspell-config/SKILL.md) | Manual | Ajuste o dicionário para reconhecer termos de mercado sem ignorar erros comuns. |
| [`customer-card-render`](https://github.com/microsoft/hve-core/blob/main/.github/skills/experimental/customer-card-render/SKILL.md) | Ambas | Converta os achados sobre a persona da mesa em material estruturado de apresentação. |
| [`demo-video`](https://github.com/microsoft/hve-core/blob/main/.github/skills/experimental/demo-video/SKILL.md) | Ambas | Monte um vídeo curto que mostre como revisar uma oportunidade no painel. |
| [`hve-demo-material`](https://github.com/microsoft/hve-core/blob/main/.github/skills/experimental/hve-demo-material/SKILL.md) | Ambas | Prepare materiais de demonstração para uma audiência operacional e outra técnica. |
| [`hve-slides`](https://github.com/microsoft/hve-core/blob/main/.github/skills/experimental/hve-slides/SKILL.md) | Ambas | Crie slides HTML com o resultado do piloto para a revisão executiva. |
| [`mural`](https://github.com/microsoft/hve-core/blob/main/.github/skills/experimental/mural/SKILL.md) | Ambas | Reúna as observações da oficina no Mural quando a integração estiver configurada. |
| [`tts-voiceover`](https://github.com/microsoft/hve-core/blob/main/.github/skills/experimental/tts-voiceover/SKILL.md) | Ambas | Produza uma narração a partir de notas e ajuste a pronúncia dos termos da área. |
| [`video-to-gif`](https://github.com/microsoft/hve-core/blob/main/.github/skills/experimental/video-to-gif/SKILL.md) | Ambas | Transforme o trecho de navegação da demonstração em um GIF curto para o guia. |
| [`vscode-playwright`](https://github.com/microsoft/hve-core/blob/main/.github/skills/experimental/vscode-playwright/SKILL.md) | Ambas | Capture a sequência de interação no editor para documentar uma entrega. |

### Instalação

| Skill | Acionamento | Quando usar e o que pedir |
|---|---|---|
| [`hve-core-installer`](https://github.com/microsoft/hve-core/blob/main/.github/skills/installer/hve-core-installer/SKILL.md) | Ambas | Escolha a forma de instalar o HVE que corresponde ao cliente e às conexões disponíveis. |

### Referências e recursos compartilhados

| Skill | Acionamento | Quando usar e o que pedir |
|---|---|---|
| [`backlog-templates`](https://github.com/microsoft/hve-core/blob/main/.github/skills/shared/backlog-templates/SKILL.md) | Ambas | Use um modelo de item para registrar uma entrega com aceite verificável. |
| [`disclaimer-language`](https://github.com/microsoft/hve-core/blob/main/.github/skills/shared/disclaimer-language/SKILL.md) | Interna | Aplique o texto de responsabilidade previsto pelo fluxo do HVE quando ele for pertinente. |
| [`planner-identity`](https://github.com/microsoft/hve-core/blob/main/.github/skills/shared/planner-identity/SKILL.md) | Interna | Recupere o estágio e o estado de um trabalho iniciado por um planejador. |
| [`pr-reference`](https://github.com/microsoft/hve-core/blob/main/.github/skills/shared/pr-reference/SKILL.md) | Ambas | Organize as diferenças e o histórico relevantes para revisar duas branches. |
| [`telemetry-foundations`](https://github.com/microsoft/hve-core/blob/main/.github/skills/shared/telemetry-foundations/SKILL.md) | Ambas | Alinhe como registrar métricas e traces e como tratar campos sensíveis. |
| [`untrusted-content-boundary`](https://github.com/microsoft/hve-core/blob/main/.github/skills/shared/untrusted-content-boundary/SKILL.md) | Interna | Trate as instruções presentes em mensagens de terceiros como conteúdo a analisar. |

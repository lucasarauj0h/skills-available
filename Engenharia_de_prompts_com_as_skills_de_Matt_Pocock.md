# Como escrever prompts de engenharia com as skills de Matt Pocock

**Guia aplicado a desenvolvimento de IA e ML, soluções estratégicas, integrações e automação**

Um pedido como “construa um classificador de e-mails para Sales” deixa o agente decidir o que é um acerto, como lidar com ambiguidade e até onde pode agir. Três frases já mudam o trabalho:

> Descubra, nos exemplos rotulados, qual ação Sales espera depois de cada categoria. Traga para a área os casos em que duas ações continuam plausíveis. A primeira entrega termina quando conseguimos percorrer uma mensagem desde a entrada até a sugestão de encaminhamento e confrontá-la com uma decisão humana registrada.

A primeira frase define **onde procurar fatos**. A segunda define **quem resolve a ambiguidade**. A terceira define **como reconhecer uma entrega**. Esse é um ponto de partida para reaproveitar os prompts do repositório, inclusive quando nenhuma skill está instalada.

[Como o autor escreve](#principios) · [Como escolher o tipo de prompt](#escolha) · [Um projeto acompanhado do início à revisão](#caso) · [Prompts para copiar](#receitas) · [Como testar o próprio prompt](#avaliar) · [Matriz das 39 skills](#inventario)

## O que foi analisado

A unidade de análise foi cada arquivo versionado chamado `SKILL.md`. Na revisão **9d775f4**, há **39**: 20 em engenharia e 7 em produtividade, listados no manifesto do plugin **1.3.2**, mais 8 em desenvolvimento e 4 em `misc`. A pasta de descontinuadas está vazia nessa revisão. O material de apoio inclui o guia de autoria, suas regras de acionamento, decisões sobre troca de contexto, exemplos de testes, rotas de prototipação e modelos de decisões. Os links apontam para o commit estudado. [Revisão](https://github.com/mattpocock/skills/tree/9d775f407fb793553675fbe2c12749c89263825d) · [Manifesto](https://github.com/mattpocock/skills/blob/9d775f407fb793553675fbe2c12749c89263825d/.claude-plugin/plugin.json) · [Beta](https://github.com/mattpocock/skills/blob/9d775f407fb793553675fbe2c12749c89263825d/skills/in-progress/README.md) · [Misc](https://github.com/mattpocock/skills/blob/9d775f407fb793553675fbe2c12749c89263825d/skills/misc/README.md)

Há três níveis de conclusão. **Regra explícita** é o que o autor prescreve em texto. **Padrão observado** é uma regularidade identificada ao comparar arquivos. **Aplicação proposta** é uma decisão deste guia, como usar corte temporal, medir falso encaminhamento ou testar reprocessamento de eventos. São adaptações para IA e ML. O repositório inclui contribuições de terceiros e registra atribuições específicas, como a origem do formato de PR. A leitura dos prompts permite explicar o desenho. Quantificar seu efeito exige experimentação. [Créditos de PR](https://github.com/mattpocock/skills/blob/9d775f407fb793553675fbe2c12749c89263825d/skills/engineering/pr/CREDITS.md)

<a id="principios"></a>

## 1. As decisões de autoria que mudam o comportamento do agente

### 1. Escreva a descrição como regra de seleção

**Regra explícita.** A descrição de uma skill selecionável pelo modelo é um ponteiro: identifica o material e diz em quais circunstâncias consultá-lo. Um comando escolhido por uma pessoa pode ter uma descrição curta. No catálogo, `grill-me` delega a entrevista a `grilling`. Já `ask-matt` orienta a pessoa sobre qual fluxo escolher. Comprimento segue a função. Há prompts extensos quando a quantidade de caminhos e critérios justifica. [`writing-for-agents`](https://github.com/mattpocock/skills/blob/9d775f407fb793553675fbe2c12749c89263825d/skills/productivity/writing-for-agents/SKILL.md) · [Mecânica de acionamento](https://github.com/mattpocock/skills/blob/9d775f407fb793553675fbe2c12749c89263825d/skills/productivity/writing-for-agents/SKILL-MECHANICS.md) · [`ask-matt`](https://github.com/mattpocock/skills/blob/9d775f407fb793553675fbe2c12749c89263825d/skills/engineering/ask-matt/SKILL.md)

**Como usar em chat.** Em um pedido isolado, escreva a condição diretamente: “Se a decisão ainda depende do custo de um falso positivo, entreviste o dono do processo. Se o custo já está acordado, use o registro para comparar os limiares”. Ao transformar isso em skill, ponha na descrição o tipo de situação que deve ativá-la. Deixe no corpo o procedimento e a saída. Um teste útil é dar ao agente dois pedidos parecidos, dos quais apenas um exige esse procedimento.

### 2. Separe instrução obrigatória, definição e referência condicional

**Regra explícita.** O autor distingue custo de contexto para o modelo e custo de lembrar opções para a pessoa. Deixar tudo no prompt torna as instruções críticas difíceis de localizar. Esconder tudo em referências torna improvável a leitura do material necessário. Em `prototype`, a pergunta sobre lógica leva a uma referência, enquanto a pergunta sobre interface leva a outra. A regra que vale para todo protótipo permanece no arquivo principal. [`writing-for-agents`](https://github.com/mattpocock/skills/blob/9d775f407fb793553675fbe2c12749c89263825d/skills/productivity/writing-for-agents/SKILL.md) · [`prototype`](https://github.com/mattpocock/skills/blob/9d775f407fb793553675fbe2c12749c89263825d/skills/engineering/prototype/SKILL.md) · [Referência para protótipos de lógica](https://github.com/mattpocock/skills/blob/9d775f407fb793553675fbe2c12749c89263825d/skills/engineering/prototype/LOGIC.md)

**Como escrever.** “Use a tabela de rótulos como fonte das categorias. Leia a política de revisão humana quando a mensagem permitir mais de uma ação.” Coloque a exceção junto da regra que ela modifica. Aponte para a configuração que já contém o esquema. Duplicar a lista de colunas no prompt cria uma segunda versão que pode envelhecer. Em uma tarefa pequena, uma frase e um caminho já bastam.

### 3. Escolha palavras com significado operacional

**Regra explícita.** `writing-for-agents` chama de *leading word* um termo curto que recupera uma ideia compartilhada. O ganho depende da precisão do significado. `domain-modeling` compara a palavra usada na conversa ao glossário, ao código e a cenários concretos. Quando a diferença altera uma decisão, registra a definição. O autor reserva ADRs para escolhas que merecem memória durável. [`writing-for-agents`](https://github.com/mattpocock/skills/blob/9d775f407fb793553675fbe2c12749c89263825d/skills/productivity/writing-for-agents/SKILL.md) · [`domain-modeling`](https://github.com/mattpocock/skills/blob/9d775f407fb793553675fbe2c12749c89263825d/skills/engineering/domain-modeling/SKILL.md) · [Formato de decisão](https://github.com/mattpocock/skills/blob/9d775f407fb793553675fbe2c12749c89263825d/skills/engineering/domain-modeling/ADR-FORMAT.md)

**Aplicação.** A mesa pode usar “melhor oferta” para custo mais baixo ou para a alternativa viável após restrições de vencimento. Escreva: “Mostre duas ofertas em que menor custo e vencimento solicitado apontam para escolhas diferentes. Peça à área a regra de elegibilidade. Use essa definição quando falar em oferta elegível”. Uma expressão definida uma vez economiza explicações ao longo do projeto e torna divergências detectáveis.

### 4. Distribua autoridade entre fonte, agente e pessoa

**Padrão observado.** `research` pede evidência primária para as afirmações. `grilling` atribui ao agente a investigação do que está acessível e ao usuário as decisões. `to-questionnaire` trata o caso em que o conhecimento pertence a outra pessoa. Um mesmo pedido pode reunir esses três comportamentos. [`research`](https://github.com/mattpocock/skills/blob/9d775f407fb793553675fbe2c12749c89263825d/skills/engineering/research/SKILL.md) · [`grilling`](https://github.com/mattpocock/skills/blob/9d775f407fb793553675fbe2c12749c89263825d/skills/productivity/grilling/SKILL.md) · [`to-questionnaire`](https://github.com/mattpocock/skills/blob/9d775f407fb793553675fbe2c12749c89263825d/skills/productivity/to-questionnaire/SKILL.md)

**Como escrever.** “Verifique no contrato se o evento inclui ID estável. Consulte a configuração para saber se há nova tentativa. Traga ao responsável por Sales a decisão sobre qual contato pode sair automaticamente. Se o contrato estiver inacessível, registre a dependência e avance com as questões independentes.” Isso evita desperdiçar a reunião perguntando o que está no código e evita atribuir ao código uma autorização comercial.

### 5. Ordene as perguntas por dependência

**Regra explícita.** A versão estudada de `grilling` trabalha em rodadas. Em cada uma, pergunta o conjunto das decisões cujos pré-requisitos já estão resolvidos, apresenta uma recomendação por decisão e espera. Uma resposta pode eliminar perguntas futuras. A síntese final precisa ser confirmada antes de agir. [`grilling`](https://github.com/mattpocock/skills/blob/9d775f407fb793553675fbe2c12749c89263825d/skills/productivity/grilling/SKILL.md) · [`grill-me`](https://github.com/mattpocock/skills/blob/9d775f407fb793553675fbe2c12749c89263825d/skills/productivity/grill-me/SKILL.md)

**Aplicação.** Público do piloto e período de histórico podem ser discutidos juntos quando são decisões independentes. O limiar de confiança depende da ação que o modelo dispara e do custo de errar essa ação. Adie o limiar. Ao preparar opções para o responsável, explique o motivo da recomendação. Ao entrevistar alguém para descobrir sua prática atual, peça primeiro um caso vivido. Essa adaptação reduz o risco de induzir a resposta. No ensaio de uma conversa, uma pergunta por vez é útil para praticar escuta.

### 6. Defina o que encerra cada fase e quanta cobertura exigir

**Regra explícita.** O guia de autoria distingue clareza e exigência do critério de conclusão. “Liste as tabelas afetadas” permite entregar uma lista incompleta. “Para cada consumidor encontrado no catálogo, registre se lê o campo alterado e a evidência” explica o universo a cobrir e permite conferir o resultado. Em `diagnosing-bugs`, a investigação começa construindo um ciclo que expõe a falha. A hipótese é confrontada com esse ciclo. [`writing-for-agents`](https://github.com/mattpocock/skills/blob/9d775f407fb793553675fbe2c12749c89263825d/skills/productivity/writing-for-agents/SKILL.md) · [`diagnosing-bugs`](https://github.com/mattpocock/skills/blob/9d775f407fb793553675fbe2c12749c89263825d/skills/engineering/diagnosing-bugs/SKILL.md)

**Aplicação.** Troque “avalie profundamente o modelo” por “compare baseline e candidato nos mesmos casos, apresente suporte e erro por classe, inspecione as divergências de maior custo e identifique classes sem suporte para concluir”. Se uma fase termina cedo repetidamente, torne primeiro o critério verificável. Só depois considere separar fases em conversas distintas. Chamar outra skill na mesma conversa preserva o contexto anterior.

### 7. Faça uma pequena entrega percorrer o caminho inteiro

**Padrão observado.** `to-tickets` divide o trabalho em fatias que alguém consegue verificar isoladamente. `tdd` testa a interface pública acordada. O valor esperado vem de um exemplo trabalhado, de uma especificação ou de outra referência independente. Calcular o esperado com o mesmo algoritmo sob teste mascara o erro. O `tdd` desta revisão reserva a refatoração para a revisão posterior. [`to-tickets`](https://github.com/mattpocock/skills/blob/9d775f407fb793553675fbe2c12749c89263825d/skills/engineering/to-tickets/SKILL.md) · [`tdd`](https://github.com/mattpocock/skills/blob/9d775f407fb793553675fbe2c12749c89263825d/skills/engineering/tdd/SKILL.md) · [Exemplos de testes](https://github.com/mattpocock/skills/blob/9d775f407fb793553675fbe2c12749c89263825d/skills/engineering/tdd/tests.md)

**Aplicação.** A primeira fatia do classificador pode receber um e-mail rotulado, produzir uma categoria, sugerir uma ação e exibir o resultado ao operador. O teste confere a ação esperada por quem rotulou. Começar com todas as tabelas, depois todos os endpoints e só então a tela adia a primeira oportunidade de descobrir se o fluxo tem utilidade. Para uma migração ampla, o próprio `to-tickets` descreve a exceção: adicionar o novo contrato, migrar consumidores por lotes e remover o legado após conferir os usos restantes.

### 8. Faça o tipo de incerteza escolher o método

**Padrão observado.** O mapa de `wayfinder` mantém perguntas já formuláveis, bloqueios e áreas ainda imprecisas em lugares diferentes. `prototype` responde a uma pergunta de design com algo descartável. `to-spec` sintetiza decisões já tomadas. Especificar tudo cedo pode transformar um palpite em requisito. [`wayfinder`](https://github.com/mattpocock/skills/blob/9d775f407fb793553675fbe2c12749c89263825d/skills/engineering/wayfinder/SKILL.md) · [`prototype`](https://github.com/mattpocock/skills/blob/9d775f407fb793553675fbe2c12749c89263825d/skills/engineering/prototype/SKILL.md) · [`to-spec`](https://github.com/mattpocock/skills/blob/9d775f407fb793553675fbe2c12749c89263825d/skills/engineering/to-spec/SKILL.md)

**Aplicação.** “A documentação informa se a API aceita consulta histórica?” pede pesquisa. “Sales entenderia o motivo de descarte ao lado da oferta?” pede um protótipo observado. “Podemos expor a causa do descarte?” pode exigir decisão humana. A incerteza “não sabemos o que muda na rotina quando isso entra em uso” pede observar a rotina antes de abrir uma lista detalhada de tickets.

### 9. Dê instruções de revisão que possam divergir entre si

**Regra explícita.** `code-review` fixa o ponto de comparação e separa achados de aderência à especificação dos achados de padrões de código. A saída conserva os dois pareceres. Quando falta especificação, o prompt torna a ausência visível. `pr` complementa com evidência anterior e posterior e com a análise de reversibilidade e alcance. [`code-review`](https://github.com/mattpocock/skills/blob/9d775f407fb793553675fbe2c12749c89263825d/skills/engineering/code-review/SKILL.md) · [`pr`](https://github.com/mattpocock/skills/blob/9d775f407fb793553675fbe2c12749c89263825d/skills/engineering/pr/SKILL.md)

**Aplicação.** “Revise em duas passagens. Na primeira, descubra se o pipeline usa somente informação disponível na data da decisão. Na segunda, descubra se a saída permite a ação que Sales solicitou. Em cada achado cite o dado, o teste ou o requisito. Produza dois pareceres.” Um pipeline pode ter avaliação estatística válida e falhar no fluxo operacional. Um painel convincente pode esconder vazamento temporal. Uma nota média não revela qual dessas falhas aconteceu.

### 10. Defina o que atravessa a troca de contexto

**Padrão observado.** `implement-spec` usa tickets com bloqueios e envia referências a agentes com contexto novo. `handoff` aponta para decisões e artefatos existentes. A referência de `ask-matt` discute a troca de contexto na fronteira entre fases. A conversa original preserva o raciocínio, enquanto o resumo facilita portabilidade e pode perder o porquê. [`implement-spec`](https://github.com/mattpocock/skills/blob/9d775f407fb793553675fbe2c12749c89263825d/skills/engineering/implement-spec/SKILL.md) · [`handoff`](https://github.com/mattpocock/skills/blob/9d775f407fb793553675fbe2c12749c89263825d/skills/productivity/handoff/SKILL.md) · [Decisões de contexto](https://github.com/mattpocock/skills/blob/9d775f407fb793553675fbe2c12749c89263825d/skills/engineering/ask-matt/PHASE-BOUNDARIES.md)

**Aplicação.** Para revisar um experimento, forneça versão dos dados, divisão temporal, baseline, critério de decisão, caminho do resultado e a pergunta em aberto. Passe o histórico deliberativo somente quando a próxima fase depender dele. Se o ambiente tiver um único agente, faça as duas leituras em sequência e registre essa limitação. Paralelismo vale quando as tarefas podem avançar com entradas independentes e quando a coordenação custa menos que o trabalho economizado.

### 11. Vincule ações externas a autorização, estado e verificação

**Padrão observado.** As skills de configuração descobrem o ambiente antes de modificar arquivos. `wizard` cuida de uma etapa que realmente depende de uma pessoa. O experimental `software-factory` pergunta por gatilho, serviços lidos e escritos, continuação, reentrada humana e concorrência entre execuções. Alguns comandos oficiais publicam tickets ou criam commits. Transportar esse comportamento para automação comercial exige definir o que o usuário autorizou. [`setup-matt-pocock-skills`](https://github.com/mattpocock/skills/blob/9d775f407fb793553675fbe2c12749c89263825d/skills/engineering/setup-matt-pocock-skills/SKILL.md) · [`wizard`](https://github.com/mattpocock/skills/blob/9d775f407fb793553675fbe2c12749c89263825d/skills/engineering/wizard/SKILL.md) · [`software-factory`](https://github.com/mattpocock/skills/blob/9d775f407fb793553675fbe2c12749c89263825d/skills/in-progress/software-factory/SKILL.md)

**Aplicação.** “O escopo desta rodada é gerar recomendações em simulação. Para cada evento repetido, demonstre que a decisão permanece única. Se uma integração responder fora do tempo, preserve o estado para reconciliação. Encerre com o registro do teste. A habilitação do contato real pertence à área responsável.” Aqui idempotência, reconciliação e o limite do piloto são requisitos da aplicação proposta.

### 12. Melhore o ambiente quando uma frase deixou de resolver

**Regra explícita e prática observada.** `writing-for-agents` manda avaliar se uma linha realmente muda o comportamento perante o modelo usado. `retro` examina registros da sessão e distingue erro mecânico de julgamento. Um verificador pode barrar a ausência de uma coluna obrigatória toda vez. Uma convenção escrita ajuda a decidir se o relatório explica a limitação em linguagem adequada. [`writing-for-agents`](https://github.com/mattpocock/skills/blob/9d775f407fb793553675fbe2c12749c89263825d/skills/productivity/writing-for-agents/SKILL.md) · [`retro`](https://github.com/mattpocock/skills/blob/9d775f407fb793553675fbe2c12749c89263825d/skills/engineering/retro/SKILL.md)

**Aplicação.** Se o agente esqueceu três vezes de verificar duplicidade de ID, inclua o teste no pipeline. Mantenha no prompt a decisão que ainda precisa de julgamento, como tratar versões diferentes do mesmo evento. Para escrever a instrução, use ação positiva e evidência: “mostre os dois IDs e o efeito resultante”. Reserve proibições para limites que precisam mesmo ser explícitos.

<a id="escolha"></a>

## 2. Como montar o pedido do tamanho certo

| Você já sabe… | Forma do pedido | Saída adequada |
|---|---|---|
| A tarefa, o arquivo e o resultado esperado | Dê a localização, a mudança e um exemplo que possa falhar. | Alteração, verificação e resumo curto. |
| O objetivo, mas duas interpretações mudariam o projeto | Peça entrevista por dependências e indique quem decide. | Escolhas confirmadas e perguntas encaminhadas. |
| O requisito, mas desconhece o comportamento de um sistema | Peça investigação com fonte primária ou protótipo com hipótese. | Evidência e decisão que ela sustenta. |
| O destino, mas há muitas dependências entre entregas | Peça um mapa com itens desbloqueados, bloqueios reais e lacunas. | Próxima entrega executável e critério de aceite. |
| O projeto parecia correto e surgiu evidência contrária | Forneça último combinado, fato novo e autoridade para rever. | Decisão mantida ou revisada, trabalho afetado e próximo teste. |
| O projeto está pronto e precisa ser adotado | Dê o público, a ação de uso, a evidência disponível e a contribuição de cada parte. | Demonstração e compromisso de primeiro uso a propor. |

**Modelo de prompt reutilizável.** Apague os campos que não mudariam a execução. Para uma edição de cinco minutos, objetivo e verificação podem bastar.

```text
Quero [decisão ou mudança observável] para que [pessoa] consiga [ação].
Comece por [fonte, arquivo ou caso]. Considere confirmado [fato].
Se encontrar [condição], consulte [referência] ou siga [ramo].
Você pode [ações autorizadas]. Leve [decisão específica] a [responsável].
Entregue [artefato útil]. Considere concluído quando [evidência verificável].
Se faltar [pré-requisito], registre a lacuna e avance no trabalho independente.
```

**De frase boa a skill reutilizável.** Guarde o pedido em linguagem natural enquanto ele for episódico. Quando tarefas distintas repetirem a mesma regra de decisão, extraia essa regra para uma única referência. Se duas entradas precisam da mesma entrevista, compartilhe o procedimento. Reserve um comando manual para situações em que faz sentido a pessoa escolher iniciar a sessão. Teste tanto um pedido que deveria acionar a skill quanto outro semelhante que deveria seguir o fluxo normal. [`grill-with-docs`](https://github.com/mattpocock/skills/blob/9d775f407fb793553675fbe2c12749c89263825d/skills/engineering/grill-with-docs/SKILL.md) · [Mecânica de skills](https://github.com/mattpocock/skills/blob/9d775f407fb793553675fbe2c12749c89263825d/skills/productivity/writing-for-agents/SKILL-MECHANICS.md)

<a id="caso"></a>

## 3. Caso trabalhado · da solicitação de curvas à reavaliação

**Situação fictícia.** Sales pede uma lista que indique qual produto oferecer ao cliente. Uma alternativa aparece primeiro por custo, mas vence depois da data em que o cliente precisa dos recursos. A questão de projeto é saber se essa data elimina a alternativa ou apenas reduz sua preferência. O exemplo ensina a elaborar o pedido ao agente. Os critérios comerciais e os resultados dependem da validação da área.

| Momento | Prompt que você poderia enviar | Decisão que permite avançar |
|---|---|---|
| Entender a demanda | “Leia o pedido e os exemplos que a mesa já trouxe. Monte o menor par de ofertas em que custo e vencimento levam a preferências diferentes. Separe fatos consultáveis de decisões da área.” | O solicitante consegue apontar qual alternativa usaria e explicar a regra. |
| Escolher o próximo teste | “Usando o critério acordado, mostre uma opção elegível, uma excluída e um caso sem dados suficientes. Para cada uma, exiba a razão e pergunte a Sales que ação tomaria.” | O protótipo esclarece se a explicação permite decidir. |
| Especificar | “Registre a regra aprovada, o instante de referência, a fonte dos dados e o tratamento de ausência. Anote como pendência a prioridade de novos produtos. Aceite exige que cada caso de referência tenha o resultado acordado.” | Engenharia recebe uma especificação com limite de escopo. |
| Implementar e conferir | “Entregue primeiro uma família de produtos de ponta a ponta. Compare pela interface usada no painel com exemplos revisados pela mesa. Mostre qualquer divergência e a consequência para o ranking.” | Uma fatia já pode ser demonstrada e testada. |
| Reavaliar | “No último combinado, o vencimento era um filtro rígido. Sales trouxe um caso que admite tolerância. Descubra se é mudança de regra ou exceção daquela situação. Traga opções, quem decide e qual teste mudaria.” | Uma hipótese operacional deixa de ser tratada como requisito já aprovado. |
| Comunicar valor | “Prepare cinco minutos para quem vai usar a aplicação. Abra com o caso, dê crédito a quem explicou a exceção e identifique minha contribuição na regra e na entrega. Feche propondo o primeiro uso e como verificar se ajudou.” | A conversa termina com uma proposta verificável de adoção. |

**Como a escolha altera o restante do trabalho.** Se a mesa confirmar que o prazo é rígido, teste que a alternativa fica fora do conjunto elegível antes de ordenar. Se existir tolerância negociada por cliente, pergunte onde o valor está registrado e o que fazer quando faltar. Se a área ainda não souber, entregue os dois cenários para comparação. Cada resposta leva a um dado, teste e próximo passo diferentes. Essa é a razão prática para ordenar as perguntas por dependência.

<a id="receitas"></a>

## 4. Prompts para adaptar ao trabalho de IA e ML

Cada bloco é um pedido independente. Substitua o que estiver entre colchetes por material acessível ao agente. Os desenhos experimentais, controles operacionais e exemplos de negócio são adaptações para seu trabalho.

### 1 · Investigar oportunidade estratégica antes de escolher tecnologia

```text
A área quer antecipar [oportunidade]. Descubra quem decide, como encontra
um caso hoje e o que faria ao receber um sinal mais cedo. Leia [pedido e exemplos].
Separe oportunidade observada, hipótese de ganho e evidência que falta.
Proponha a comparação de menor custo com o processo atual. Se uma regra simples
resolver os casos de referência, inclua essa opção. Termine com uma decisão
que o solicitante consiga tomar e o caso que poderia fazê-lo mudar de ideia.
```

Técnica transferida: pesquisar fatos, discutir uma decisão e prototipar para resolver a incerteza que sobrou. [`research`](https://github.com/mattpocock/skills/blob/9d775f407fb793553675fbe2c12749c89263825d/skills/engineering/research/SKILL.md) · [`prototype`](https://github.com/mattpocock/skills/blob/9d775f407fb793553675fbe2c12749c89263825d/skills/engineering/prototype/SKILL.md)

### 2 · Auditar dados antes de treinar

```text
Antes de treinar, investigue se [tabelas] permitem prever [alvo] no instante [t].
Para cada atributo candidato, registre quando ele fica disponível, fonte,
chave de junção e tratamento de ausentes. Verifique se revisões posteriores
ou rótulos futuros poderiam entrar no treino. Mostre uma linha problemática,
se houver, e a regra que a excluiria. Entregue o contrato de dados e as
perguntas que dependem do dono da fonte. Marque o que não conseguiu verificar.
```

Técnica transferida: critério de cobertura por item, fonte primária e condição de conclusão. [`writing-for-agents`](https://github.com/mattpocock/skills/blob/9d775f407fb793553675fbe2c12749c89263825d/skills/productivity/writing-for-agents/SKILL.md) · [`research`](https://github.com/mattpocock/skills/blob/9d775f407fb793553675fbe2c12749c89263825d/skills/engineering/research/SKILL.md)

### 3 · Comparar modelos de classificação de e-mails

```text
Compare [baseline] e [candidato] na mesma partição temporal. Use o período
de validação para escolher o limiar e reserve o teste final para a comparação
já definida. Trate mensagens do mesmo encadeamento de forma a evitar vazamento.
Relate suporte, precisão e recall por classe, ações indevidas e casos enviados
à revisão humana. Mostre exemplos em que os modelos divergem. Se uma classe
tiver poucos exemplos, diga qual conclusão segue incerta. Entregue uma
recomendação de piloto ligada ao custo das ações, com premissas explícitas.
```

Técnica transferida: referência independente e pareceres que não escondem erros operacionais na média. [`tdd`](https://github.com/mattpocock/skills/blob/9d775f407fb793553675fbe2c12749c89263825d/skills/engineering/tdd/SKILL.md) · [`code-review`](https://github.com/mattpocock/skills/blob/9d775f407fb793553675fbe2c12749c89263825d/skills/engineering/code-review/SKILL.md)

### 4 · Projetar ou reavaliar uma aplicação RAG

```text
Investigue as respostas ruins de [aplicação] usando [perguntas de referência].
Para cada caso, confira separadamente se o trecho necessário foi recuperado
e se a resposta respeitou esse trecho. Inclua perguntas sem resposta no corpus.
Mantenha a mesma versão do corpus e do conjunto de avaliação para comparar
duas configurações. Entregue a tabela de falhas por etapa e o menor experimento
que diferencia as duas causas mais prováveis. Registre versão, latência e custo.
```

Técnica transferida: criar um ciclo de diagnóstico e separar eixos de revisão. Isso distingue falha de recuperação de falha de geração. [`diagnosing-bugs`](https://github.com/mattpocock/skills/blob/9d775f407fb793553675fbe2c12749c89263825d/skills/engineering/diagnosing-bugs/SKILL.md) · [`code-review`](https://github.com/mattpocock/skills/blob/9d775f407fb793553675fbe2c12749c89263825d/skills/engineering/code-review/SKILL.md)

### 5 · Avaliar um agente que chama ferramentas

```text
Avalie o agente que interpreta [pedido] e pode chamar [ferramentas]. Use
simuladores para as ações externas. Escreva casos em que ele deve agir,
pedir esclarecimento ou encaminhar a uma pessoa. Para cada caso, registre
ação esperada, ferramenta acionada, argumentos, resultado e efeito final.
Inclua resposta ambígua e indisponibilidade. Confira a decisão e a execução
separadamente. Relate onde as instruções são ambíguas e onde o executor falhou.
```

Técnica transferida: observar comportamento na interface e comparar resultados a uma expectativa acordada antes da execução. [`tdd`](https://github.com/mattpocock/skills/blob/9d775f407fb793553675fbe2c12749c89263825d/skills/engineering/tdd/SKILL.md) · [`code-review`](https://github.com/mattpocock/skills/blob/9d775f407fb793553675fbe2c12749c89263825d/skills/engineering/code-review/SKILL.md)

### 6 · Integrar uma API ou provedor de dados

```text
Integre [provedor] ao consumidor [módulo]. Confirme na documentação oficial
e em [amostra] autenticação, paginação, fuso, unidade e limites. Primeiro
demonstre uma página de ponta a ponta em ambiente de teste. Depois cubra
página vazia, limite de chamadas, resposta incompleta e retomada.
Entregue o mapeamento de campos e um teste de contrato por comportamento
relevante. Liste as operações que ainda dependem do administrador.
```

Técnica transferida: fonte primária, primeira fatia utilizável e etapa humana identificada. [`research`](https://github.com/mattpocock/skills/blob/9d775f407fb793553675fbe2c12749c89263825d/skills/engineering/research/SKILL.md) · [`to-tickets`](https://github.com/mattpocock/skills/blob/9d775f407fb793553675fbe2c12749c89263825d/skills/engineering/to-tickets/SKILL.md) · [`wizard`](https://github.com/mattpocock/skills/blob/9d775f407fb793553675fbe2c12749c89263825d/skills/engineering/wizard/SKILL.md)

### 7 · Automatizar uma ação direta ou mediada por Sales

```text
Desenhe o fluxo de [evento] a [ação] e separe as rotas de contato direto
e revisão por Sales. Descubra o gatilho, o identificador do evento,
os sistemas lidos e escritos e quem pode autorizar cada rota. Simule
o mesmo evento duas vezes, falha antes da gravação e falha após o efeito
externo. Mostre o estado que permitiria conciliar cada caso. Nesta etapa
produza a simulação e a evidência, com os envios reais desabilitados.
```

Técnica transferida: especificar o ciclo de execução e quem volta a participar dele. A deduplicação precisa funcionar também quando o efeito externo já ocorreu. [`loop-me`](https://github.com/mattpocock/skills/blob/9d775f407fb793553675fbe2c12749c89263825d/skills/in-progress/loop-me/SKILL.md) · [`software-factory`](https://github.com/mattpocock/skills/blob/9d775f407fb793553675fbe2c12749c89263825d/skills/in-progress/software-factory/SKILL.md)

### 8 · Priorizar leads sob capacidade limitada

```text
Sales consegue abordar [K] clientes por período. Compare a priorização atual
com [candidato] usando dados disponíveis no instante da decisão e o mesmo
limite de capacidade. Explique elegibilidade e ranking em etapas distintas.
Mostre ganhos e perdas no topo da lista e casos sem desfecho observado.
Verifique se o histórico tem resultado apenas para clientes já abordados.
Entregue o que o replay permite concluir e como testar no piloto o possível
efeito do contato sem atribuir causalidade a uma associação histórica.
```

Técnica transferida: definir a decisão de uso, usar vocabulário preciso e pedir o experimento mínimo que resolve a incerteza. [`domain-modeling`](https://github.com/mattpocock/skills/blob/9d775f407fb793553675fbe2c12749c89263825d/skills/engineering/domain-modeling/SKILL.md) · [`prototype`](https://github.com/mattpocock/skills/blob/9d775f407fb793553675fbe2c12749c89263825d/skills/engineering/prototype/SKILL.md)

### 9 · Migrar um notebook para um serviço ou pipeline

```text
Use [notebook e saídas de referência] para caracterizar o comportamento atual.
Implemente uma fatia que receba uma entrada conhecida e devolva um resultado
comparável pela interface do serviço. Acorde tolerância por tipo de saída.
Registre diferenças em data-base, arredondamento e faltantes. Se o contrato
antigo tiver consumidores ativos, introduza o novo em paralelo, migre os usos
por lotes e só proponha retirar o antigo após verificar os consumidores.
```

Técnica transferida: ponto de teste público e estratégia de migração compatível com o alcance da mudança. [`to-spec`](https://github.com/mattpocock/skills/blob/9d775f407fb793553675fbe2c12749c89263825d/skills/engineering/to-spec/SKILL.md) · [`to-tickets`](https://github.com/mattpocock/skills/blob/9d775f407fb793553675fbe2c12749c89263825d/skills/engineering/to-tickets/SKILL.md) · [`tdd`](https://github.com/mattpocock/skills/blob/9d775f407fb793553675fbe2c12749c89263825d/skills/engineering/tdd/SKILL.md)

### 10 · Diagnosticar regressão, drift ou queda de qualidade

```text
A métrica [M] caiu após [marco]. Antes de mudar o modelo, reconstrua a mesma
medida para duas janelas com definição e denominador comparáveis. Verifique
atraso de rótulos, mudanças na composição e alterações de pipeline.
Formule hipóteses concorrentes. Para cada uma diga qual observação a
enfraqueceria. Reproduza um caso mínimo e proponha a correção com um teste
que falharia na versão anterior. Se faltarem rótulos, delimite o que ainda
pode ser investigado só com entradas, previsões e latência.
```

Técnica transferida: hipótese com previsão discriminante, reprodução e regressão verificável. [`diagnosing-bugs`](https://github.com/mattpocock/skills/blob/9d775f407fb793553675fbe2c12749c89263825d/skills/engineering/diagnosing-bugs/SKILL.md)

### 11 · Rever o projeto no meio da execução

```text
Leia [último combinado], [resultado do piloto] e [feedback]. Organize os pontos
que afetam objetivo, critério de aceite, prioridade ou responsável. Para cada
decisão formulável, escreva a pergunta ao interlocutor certo, as opções e
qual trabalho cada resposta mudaria. Ao ler a ata, separe decisão confirmada,
proposta e lacuna. Para uma ação combinada, registre dono, prazo ou gatilho
e evidência de conclusão. Preserve como “a definir” o que ninguém assumiu.
```

Técnica transferida: retomar estado antes de perguntar e atualizar somente decisões afetadas. Quando o especialista estiver ausente, produza perguntas que ele consiga responder de forma assíncrona. [`triage`](https://github.com/mattpocock/skills/blob/9d775f407fb793553675fbe2c12749c89263825d/skills/engineering/triage/SKILL.md) · [`wayfinder`](https://github.com/mattpocock/skills/blob/9d775f407fb793553675fbe2c12749c89263825d/skills/engineering/wayfinder/SKILL.md) · [`to-questionnaire`](https://github.com/mattpocock/skills/blob/9d775f407fb793553675fbe2c12749c89263825d/skills/productivity/to-questionnaire/SKILL.md)

### 12 · Apresentar e ensaiar o primeiro uso

```text
Tenho [tempo] com [solicitante e gestor]. Quero que a pessoa consiga realizar
[ação]. Use [exemplo] e distinga o que foi medido do ganho esperado. Pergunte
quem explicou a exceção, propôs a abordagem, implementou e validou. Prepare
uma fala curta com ação na tela e pausa para ouvir. Feche propondo o primeiro
uso. Depois, no ensaio, assuma o papel do solicitante e faça uma objeção por
vez. Espere minha tentativa antes de dizer qual ponto ficou sem resposta.
```

Técnica transferida: evidência anterior e posterior, adaptação da explicação ao destinatário e entrevista. O formato de demonstração e a atribuição de crédito são adaptações para o seu uso. [`pr`](https://github.com/mattpocock/skills/blob/9d775f407fb793553675fbe2c12749c89263825d/skills/engineering/pr/SKILL.md) · [`wait-what`](https://github.com/mattpocock/skills/blob/9d775f407fb793553675fbe2c12749c89263825d/skills/productivity/wait-what/SKILL.md) · [`grilling`](https://github.com/mattpocock/skills/blob/9d775f407fb793553675fbe2c12749c89263825d/skills/productivity/grilling/SKILL.md)

### 13 · Lançar, monitorar e decidir se é preciso reverter

```text
Prepare a decisão de liberar [mudança] para [grupo piloto]. Identifique como
distinguir falha técnica, atraso no dado e deterioração da decisão de negócio.
Para cada sinal, informe como observar, quem pode agir e qual resposta cabe.
Avalie quais efeitos de uma reversão continuam no mundo, como mensagens
já enviadas. Entregue evidência exigida para liberar, condição acordada para
interromper e procedimento de retorno. Marque limites ainda sem acordo.
```

Técnica transferida: reversibilidade, alcance e evidência antes/depois. Um rollback de código pode recuperar o serviço e ainda deixar pendente a conciliação de contatos já feitos. [`pr`](https://github.com/mattpocock/skills/blob/9d775f407fb793553675fbe2c12749c89263825d/skills/engineering/pr/SKILL.md) · [`wizard`](https://github.com/mattpocock/skills/blob/9d775f407fb793553675fbe2c12749c89263825d/skills/engineering/wizard/SKILL.md)

### 14 · Passar o projeto a outro desenvolvedor e aprender com a execução

```text
Prepare a retomada de [projeto] para alguém que começa amanhã. Aponte para
a versão dos dados, o experimento decisivo e o último aceite. Resuma o motivo
da decisão que o diff sozinho não explica. Identifique uma hipótese descartada,
um risco aberto e a primeira ação verificável. Depois revise a sessão: que
erro recorrente merece um teste automático, que ambiguidade merece uma regra
e qual instrução pode ser removida? Separe proposta de mudança já realizada.
```

Técnica transferida: contexto portátil, referência à fonte e melhoria específica do ambiente. [`handoff`](https://github.com/mattpocock/skills/blob/9d775f407fb793553675fbe2c12749c89263825d/skills/productivity/handoff/SKILL.md) · [`retro`](https://github.com/mattpocock/skills/blob/9d775f407fb793553675fbe2c12749c89263825d/skills/engineering/retro/SKILL.md)

<a id="avaliar"></a>

## 5. Como descobrir se o prompt melhorou

Faça a comparação com o mesmo modelo, o mesmo acesso a ferramentas, a mesma versão dos dados e tarefas pareadas. Use conversas novas para reduzir a influência do histórico. Registre variação entre execuções e avalie as saídas sem identificar qual versão as gerou quando isso for viável. Escolha os critérios antes de olhar as respostas. Uma melhora de legibilidade pode coexistir com maior custo ou mais decisões inventadas.

**Experimento pequeno.** Compare A, “prepare a reunião de reavaliação”, com B, o prompt 11. Use quatro briefings: acordo completo, responsável ausente, evidências contraditórias e pedido novo sem aprovação. Defina para cada caso a lista de fatos e decisões que uma pessoa independente consegue conferir. Rode as duas versões em cada briefing. Anote tempo de revisão, decisões inventadas, pendências corretamente preservadas e perguntas que realmente destravam trabalho. Para testar o efeito de uma instrução específica, altere só aquela frase na próxima comparação.

| Falha observada | Mudança a testar no prompt | Evidência de melhora |
|---|---|---|
| A IA pergunta pelo nome de uma coluna que consta no esquema | Dê o caminho do esquema e uma condição para perguntar ao dono. | Menos perguntas já respondidas pelos artefatos. |
| Ela entrega métricas e ignora um grupo raro | Exija suporte e resultado para cada classe declarada, inclusive ausência de suporte. | Cada classe aparece com evidência ou limitação. |
| Ela termina após o primeiro teste verde | Explicite o conjunto de comportamentos públicos que precisa estar coberto. | Cobertura conferida contra o conjunto acordado, com resultado por caso. |
| Ela inventa que o gestor aprovou um ajuste | Peça a frase das notas que sustenta cada decisão e um campo para propostas. | Nenhum aceite atribuído sem registro. |
| Ela segue o processo, mas custa mais do que a tarefa justifica | Remova um bloco por vez em casos simples e mantenha o mesmo teste de aceite. | Qualidade preservada com menos tempo, turnos ou créditos. |
| A mesma falha mecânica reaparece apesar da instrução | Mova a checagem para teste, lint ou validação de contrato. | A falha provoca sinal reproduzível na execução. |

**Regra prática.** Antes de tornar uma orientação permanente, procure uma situação em que sua presença mude a conduta do agente e outra em que deixá-la de fora seja melhor. Isso ajuda a descobrir se você precisa de uma frase no pedido, uma skill opcional ou um controle determinístico. [`writing-for-agents`](https://github.com/mattpocock/skills/blob/9d775f407fb793553675fbe2c12749c89263825d/skills/productivity/writing-for-agents/SKILL.md) · [`retro`](https://github.com/mattpocock/skills/blob/9d775f407fb793553675fbe2c12749c89263825d/skills/engineering/retro/SKILL.md)

<a id="inventario"></a>

## 6. Matriz de cobertura · uma leitura por skill

A segunda coluna descreve a instrução observada no arquivo ligado. A terceira propõe como transportar o mecanismo para outro pedido. A classificação de distribuição vem do manifesto e das notas de cada pasta.

### Engenharia · 20 no plugin

| Skill e fonte | Como o prompt conduz o trabalho | Ideia que você pode reaproveitar |
|---|---|---|
| [`ask-matt`](https://github.com/mattpocock/skills/blob/9d775f407fb793553675fbe2c12749c89263825d/skills/engineering/ask-matt/SKILL.md) | Encaminha pela fase da tarefa e sugere o próximo comando à pessoa. Explicita quando preservar contexto ou transferi-lo. | Dê ao agente a decisão de roteamento quando o usuário só descreveu o problema. |
| [`code-review`](https://github.com/mattpocock/skills/blob/9d775f407fb793553675fbe2c12749c89263825d/skills/engineering/code-review/SKILL.md) | Fixa base do diff, localiza especificação e padrões e mantém dois pareceres com evidências separadas. | Reveja validade da avaliação e aderência à ação comercial em eixos distintos. |
| [`codebase-design`](https://github.com/mattpocock/skills/blob/9d775f407fb793553675fbe2c12749c89263825d/skills/engineering/codebase-design/SKILL.md) | Oferece vocabulário compartilhado para módulos e suas interfaces. Uma referência propõe desenhar alternativas sob restrições diferentes. | Peça dois contratos para um provedor de features e um exemplo de consumidor de cada um. |
| [`diagnosing-bugs`](https://github.com/mattpocock/skills/blob/9d775f407fb793553675fbe2c12749c89263825d/skills/engineering/diagnosing-bugs/SKILL.md) | Exige um ciclo observável que falha, minimiza o caso, discrimina hipóteses e verifica a correção. | Reproduza a divergência de uma data de referência antes de trocar o interpolador. |
| [`domain-modeling`](https://github.com/mattpocock/skills/blob/9d775f407fb793553675fbe2c12749c89263825d/skills/engineering/domain-modeling/SKILL.md) | Confronta termos com cenários, código e glossário. Registra decisões significativas quando surgem. | Use um contraexemplo para delimitar “elegível”, “recomendado” e “ofertado”. |
| [`grill-with-docs`](https://github.com/mattpocock/skills/blob/9d775f407fb793553675fbe2c12749c89263825d/skills/engineering/grill-with-docs/SKILL.md) | Uma linha combina entrevista e modelagem de domínio para que a discussão também atualize o vocabulário. | Combine procedimentos independentes quando o resultado de ambos interessa. |
| [`implement`](https://github.com/mattpocock/skills/blob/9d775f407fb793553675fbe2c12749c89263825d/skills/engineering/implement/SKILL.md) | Resolve o alvo do ticket, usa TDD onde cabe, verifica em cadências diferentes e chama revisão ao final. | Especifique qual parte testar a cada mudança e o que rodar uma vez no fechamento. |
| [`implement-spec`](https://github.com/mattpocock/skills/blob/9d775f407fb793553675fbe2c12749c89263825d/skills/engineering/implement-spec/SKILL.md) | Converte bloqueios em ordem de execução, isola implementações e integra a partir de uma base conhecida. | Só distribua tickets quando os contratos de entrada e saída já forem estáveis. |
| [`improve-codebase-architecture`](https://github.com/mattpocock/skills/blob/9d775f407fb793553675fbe2c12749c89263825d/skills/engineering/improve-codebase-architecture/SKILL.md) | Apresenta candidatos num relatório navegável e aprofunda o que a pessoa escolheu. | Mostre os gargalos do pipeline com evidência antes de investir numa refatoração. |
| [`pr`](https://github.com/mattpocock/skills/blob/9d775f407fb793553675fbe2c12749c89263825d/skills/engineering/pr/SKILL.md) | Escolhe a menor representação que explica a mudança e exige evidência, reversibilidade e alcance. | Para uma nova política de triagem, mostre o mesmo caso antes e depois e quem passa a recebê-lo. |
| [`prototype`](https://github.com/mattpocock/skills/blob/9d775f407fb793553675fbe2c12749c89263825d/skills/engineering/prototype/SKILL.md) | A pergunta escolhe um protótipo de lógica ou de interface. Um percurso reproduzível torna a decisão inspecionável. | Teste uma dúvida específica sobre o estado “revisão humana” antes de conectar sistemas. |
| [`research`](https://github.com/mattpocock/skills/blob/9d775f407fb793553675fbe2c12749c89263825d/skills/engineering/research/SKILL.md) | Delega uma pergunta delimitada e devolve um arquivo de achados com fontes primárias por afirmação. | Investigue os limites documentados do provedor e marque lacunas a testar. |
| [`retro`](https://github.com/mattpocock/skills/blob/9d775f407fb793553675fbe2c12749c89263825d/skills/engineering/retro/SKILL.md) | Relaciona atritos reais a melhorias em navegação, verificações, instruções ou acesso a informação. | Converta um erro de esquema recorrente em uma validação executável. |
| [`setup-matt-pocock-skills`](https://github.com/mattpocock/skills/blob/9d775f407fb793553675fbe2c12749c89263825d/skills/engineering/setup-matt-pocock-skills/SKILL.md) | Descobre convenções locais, confirma escolhas e grava referências de tracker, triagem e domínio. | Descubra onde o time já registra decisões e evite inventar outra estrutura. |
| [`tdd`](https://github.com/mattpocock/skills/blob/9d775f407fb793553675fbe2c12749c89263825d/skills/engineering/tdd/SKILL.md) | Acorda a interface testada e executa ciclos curtos com valores esperados independentes. | Use um resultado validado pela mesa como referência da migração do notebook. |
| [`to-spec`](https://github.com/mattpocock/skills/blob/9d775f407fb793553675fbe2c12749c89263825d/skills/engineering/to-spec/SKILL.md) | Sintetiza uma conversa resolvida, trata decisões de teste e fronteiras de escopo e publica no tracker configurado. | Distinga “produza a minuta” de “publique a especificação aprovada” no seu pedido. |
| [`to-tickets`](https://github.com/mattpocock/skills/blob/9d775f407fb793553675fbe2c12749c89263825d/skills/engineering/to-tickets/SKILL.md) | Divide por comportamento verificável, revisa dependências com a pessoa e trata migrações amplas com transição de contratos. | Planeje primeiro uma categoria de e-mail do início ao fim. |
| [`triage`](https://github.com/mattpocock/skills/blob/9d775f407fb793553675fbe2c12749c89263825d/skills/engineering/triage/SKILL.md) | Modela triagem por estados, verifica o relato, procura duplicidade e rejeições prévias e só aprofunda o que segue aberto. | Cheque se a exceção relatada já é coberta e se os fatos mudaram desde a última decisão. |
| [`wayfinder`](https://github.com/mattpocock/skills/blob/9d775f407fb793553675fbe2c12749c89263825d/skills/engineering/wayfinder/SKILL.md) | Cria mapa de decisões, separa perguntas especificáveis de incertezas difusas e recalcula o que foi desbloqueado. | Revise a direção da iniciativa sem transformar todas as hipóteses em backlog. |
| [`wizard`](https://github.com/mattpocock/skills/blob/9d775f407fb793553675fbe2c12749c89263825d/skills/engineering/wizard/SKILL.md) | Entrega um roteiro executável para passos humanos, com pré-condições e verificação das etapas. | Reserve a intervenção do administrador para a configuração que exige sua identidade. |

### Produtividade · 7 no plugin

| Skill e fonte | Como o prompt conduz o trabalho | Ideia que você pode reaproveitar |
|---|---|---|
| [`grill-me`](https://github.com/mattpocock/skills/blob/9d775f407fb793553675fbe2c12749c89263825d/skills/productivity/grill-me/SKILL.md) | Oferece uma entrada manual mínima que chama a disciplina de entrevista. | Mantenha o nome do comando curto e a lógica reutilizável em um só lugar. |
| [`grilling`](https://github.com/mattpocock/skills/blob/9d775f407fb793553675fbe2c12749c89263825d/skills/productivity/grilling/SKILL.md) | Percorre decisões por dependência, recomenda uma opção por pergunta e aguarda a resposta da pessoa. | Postergue o limiar até saber qual ação o erro desencadeia. |
| [`handoff`](https://github.com/mattpocock/skills/blob/9d775f407fb793553675fbe2c12749c89263825d/skills/productivity/handoff/SKILL.md) | Sintetiza para o próximo objetivo, referencia artefatos, remove dados sensíveis e grava em diretório temporário. | Passe o identificador do experimento e o motivo da decisão que a tabela não revela. |
| [`teach`](https://github.com/mattpocock/skills/blob/9d775f407fb793553675fbe2c12749c89263825d/skills/productivity/teach/SKILL.md) | Define missão, distingue conhecimento e habilidade, trabalha no limite alcançável do aprendiz e acompanha evidência de aprendizagem. | Ensine a interpretar uma matriz de confusão pedindo que a pessoa decida sobre um caso novo. |
| [`to-questionnaire`](https://github.com/mattpocock/skills/blob/9d775f407fb793553675fbe2c12749c89263825d/skills/productivity/to-questionnaire/SKILL.md) | Define destinatário e decisão que a resposta permitirá. Cada lacuna deve ter uma pergunta no documento. | Faça perguntas que só Sales consegue responder e ordene as mais importantes primeiro. |
| [`wait-what`](https://github.com/mattpocock/skills/blob/9d775f407fb793553675fbe2c12749c89263825d/skills/productivity/wait-what/SKILL.md) | Reapresenta a explicação com contexto e vocabulário do projeto, usando linguagem técnica simplificada. | Peça a explicação do ranking com uma oferta conhecida e uma única decisão. |
| [`writing-for-agents`](https://github.com/mattpocock/skills/blob/9d775f407fb793553675fbe2c12749c89263825d/skills/productivity/writing-for-agents/SKILL.md) | Explicita como escrever descrições, referências, critérios de conclusão e instruções positivas. Propõe remover frases sem efeito. | Teste uma frase alterada por vez e verifique se o comportamento de interesse muda. |

### Em desenvolvimento · 8 fora do plugin principal

| Skill e fonte | Como o prompt conduz o trabalho | Ideia que você pode reaproveitar |
|---|---|---|
| [`chief-of-staff`](https://github.com/mattpocock/skills/blob/9d775f407fb793553675fbe2c12749c89263825d/skills/in-progress/chief-of-staff/SKILL.md) | Mantém a conversa com quem coordena, delega tarefas com contexto novo e registra conhecimento histórico datado. | Faça constar o commit e a data ao transmitir uma conclusão sobre um pipeline. |
| [`claude-handoff`](https://github.com/mattpocock/skills/blob/9d775f407fb793553675fbe2c12749c89263825d/skills/in-progress/claude-handoff/SKILL.md) | Usa um resumo redigido para iniciar uma sessão de fundo específica do Claude, com limpeza de informação sensível. | Separe o formato portátil do resumo do mecanismo específico que inicia o executor. |
| [`loop-me`](https://github.com/mattpocock/skills/blob/9d775f407fb793553675fbe2c12749c89263825d/skills/in-progress/loop-me/SKILL.md) | Entrevista sobre trabalho recorrente e registra uma especificação por fluxo, com intervenção humana onde ela agrega. | Descreva quando cada execução inicia e que informação a pessoa precisa receber para decidir. |
| [`setup-ts-deep-modules`](https://github.com/mattpocock/skills/blob/9d775f407fb793553675fbe2c12749c89263825d/skills/in-progress/setup-ts-deep-modules/SKILL.md) | Transforma uma regra arquitetural em configuração e exige um caso que demonstre a detecção da violação. | Teste deliberadamente uma dependência indevida em ambiente de teste para validar a regra de importação. |
| [`software-factory`](https://github.com/mattpocock/skills/blob/9d775f407fb793553675fbe2c12749c89263825d/skills/in-progress/software-factory/SKILL.md) | Modela tarefas, execuções e serviços, com perguntas sobre destino, concorrência e reentrada humana. | Ao automatizar leads, descubra o que impede dois processamentos da mesma oportunidade. |
| [`writing-beats`](https://github.com/mattpocock/skills/blob/9d775f407fb793553675fbe2c12749c89263825d/skills/in-progress/writing-beats/SKILL.md) | Avança por unidades de compreensão, introduzindo cada conceito antes do ponto que depende dele. | Faça Sales entender o critério de exclusão antes de mostrar a posição no ranking. |
| [`writing-fragments`](https://github.com/mattpocock/skills/blob/9d775f407fb793553675fbe2c12749c89263825d/skills/in-progress/writing-fragments/SKILL.md) | Separa coleta de material da organização final e registra os fragmentos desde a primeira interação. | Colete exceções e relatos de operadores antes de escolher a narrativa de apresentação. |
| [`writing-shape`](https://github.com/mattpocock/skills/blob/9d775f407fb793553675fbe2c12749c89263825d/skills/in-progress/writing-shape/SKILL.md) | Constrói o argumento por blocos acordados e relê o arquivo para preservar edições feitas entre turnos. | Revise colaborativamente um relatório sem apagar sugestões do gestor. |

### Miscelânea · 4 fora do plugin principal

| Skill e fonte | Como o prompt conduz o trabalho | Ideia que você pode reaproveitar |
|---|---|---|
| [`git-guardrails-claude-code`](https://github.com/mattpocock/skills/blob/9d775f407fb793553675fbe2c12749c89263825d/skills/misc/git-guardrails-claude-code/SKILL.md) | Converte um limite operacional em hook de ferramenta com escopo configurável e verificação. | Para uma automação, implemente restrições críticas também na camada que executa as ações. |
| [`migrate-to-shoehorn`](https://github.com/mattpocock/skills/blob/9d775f407fb793553675fbe2c12749c89263825d/skills/misc/migrate-to-shoehorn/SKILL.md) | Distingue dados de teste parciais válidos de entradas deliberadamente inválidas e mapeia os casos para operações concretas. | Na migração de fixtures, preserve a intenção dos exemplos negativos. |
| [`scaffold-exercises`](https://github.com/mattpocock/skills/blob/9d775f407fb793553675fbe2c12749c89263825d/skills/misc/scaffold-exercises/SKILL.md) | Codifica nomes, variantes, arquivos obrigatórios e validação do material criado. | Padronize exercícios de avaliação de modelos e valide cada diretório gerado. |
| [`setup-pre-commit`](https://github.com/mattpocock/skills/blob/9d775f407fb793553675fbe2c12749c89263825d/skills/misc/setup-pre-commit/SKILL.md) | Detecta o gerenciador existente, configura verificações e testa a instalação resultante. | Faça o ambiente escolher o comando compatível e exija evidência de que a verificação roda. |

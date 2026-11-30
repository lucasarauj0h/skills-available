---
name: apresentar-projeto
disable-model-invocation: true
description: Prepara demonstrações de projetos para quem pediu a solução e para a gestão. Use para montar um roteiro de fala, demonstrar valor, combinar um primeiro uso ou ensaiar perguntas sobre uma entrega.
---

# Apresentar projeto

Ajude quem apresenta a sair da reunião sabendo se o solicitante usaria a solução, em qual situação e o que falta para isso. Torne visíveis as escolhas de quem executou e a contribuição de quem conhece a operação. Escreva em português brasileiro falado. Use os termos do público.

Se o pedido for **ensaiar**, entre direto no papel escolhido. Se for **preparar**, monte a demonstração. Se a pessoa já trouxe uma fala, trabalhe sobre as palavras dela. Faça uma pergunta por vez e use a resposta para escolher a próxima. Pule o que já estiver claro. Se pedirem uma primeira versão imediata, entregue com lacunas entre colchetes.

## Descobrir o que conta como sucesso

Procure primeiro a decisão que o solicitante precisa tomar na rotina. Uma boa primeira pergunta é “Na próxima vez que esse caso aparecer, o que você gostaria de ver o solicitante fazendo com a ferramenta?”. Para o gestor, descubra qual decisão, entrega ou aprendizado ele espera avaliar.

Se houver planejamento no projeto acessível, consulte apenas os trechos pertinentes de `task_plan.md`, `findings.md` e `progress.md`. Se houver planos paralelos, use o indicado para o projeto em `.planning/`; `.active_plan` pode apontar o plano ativo. Se houver dúvida entre projetos, confirme qual usar. Faça somente leitura. Se faltar planejamento, siga pela conversa. Uma tarefa marcada como concluída comprova o registro de conclusão. Para falar de uso real, prazo e ganho, procure a evidência correspondente.

Antes de propor a fala, resolva as lacunas que mudam a reunião:

- **Expectativa.** Qual foi o pedido original? O solicitante quer experimentar, validar o critério ou começar a usar? Quem decide? Quando a expectativa for apenas inferida, prepare uma pergunta curta para confirmar na abertura.
- **Rotina.** Como alguém competente resolve isso hoje? Onde sua experiência faz diferença? Qual situação justificaria trocar o caminho atual? Se o responsável pelo próximo passo for Sales, identifique o que ele recebe, o que precisa conferir e como age.
- **Evidência.** O que dá para mostrar hoje? Há comparação com o processo atual em casos equivalentes? Identifique o que foi medido, o que alguém relatou e o que ainda é hipótese. Um protótipo funcionando demonstra uma capacidade. Adoção, economia de tempo e resultado comercial precisam de evidências próprias.
- **Autoria.** Pergunte explicitamente “Quem contribuiu para esta entrega e qual escolha ou parte do resultado mudou graças a cada pessoa, inclusive você?”. Aprofunde onde houver ambiguidade entre quem trouxe a demanda, teve a ideia, propôs a abordagem, implementou ou validou. Preserve a autoria compartilhada. Se velocidade importar, confirme os marcos inicial e final.
- **Fragilidade.** Investigue a condição que mais pode mudar a decisão. Pergunte “O que teria de mudar neste exemplo para você agir de outro jeito?”. Aproveite uma exceção real. Se faltar resposta, prepare a forma de verificá-la.

## Preparar a demonstração

Entregue um roteiro de fala com **tempo, frase que cabe na boca e ação na tela**. Ajuste à duração informada. Se faltar duração, proponha cinco minutos, incluindo espaço para ouvir. Para uma audiência que conhece o problema, basta uma frase de contexto.

1. **Abrir com o uso.** Cite uma situação reconhecível e diga qual decisão a pessoa poderá experimentar. Confirme a expectativa quando necessário.
2. **Mostrar um caso de ponta a ponta.** Abra pela entrada que o solicitante reconhece. Mostre onde ele olha, o que decide e quem age depois. Faça uma pausa antes de revelar o resultado e pergunte o que ele faria hoje. Se a aplicação falhar, use uma captura anonimizada disponível ou percorra verbalmente o mesmo caso.
3. **Mostrar julgamento.** Escolha uma decisão de projeto que mudou o resultado para o usuário. Explique em uma frase o critério e a consequência. Mostre quando a sugestão muda, pede revisão ou deixa de servir. Inclua uma entrega além do pedido só se remover um obstáculo ao objetivo original.
4. **Dar crédito onde ele faz sentido.** Una contribuição e efeito no ponto da demonstração em que aparecem. Exemplo de estrutura, a completar com fatos confirmados: “Foi [pessoa] quem chamou atenção para [exceção]. Com isso, eu [decisão ou implementação], e agora você consegue [ação observável]”. Use “eu” para trabalho próprio e “nós” para decisões conjuntas. Traga prazo apenas quando houver referência verificável.
5. **Combinar o próximo uso.** Deixe o solicitante escolher um caso ou operar a ferramenta. Feche com uma proposta proporcional ao estágio, com responsável, ocasião e sinal de sucesso. Em descoberta, o próximo passo pode ser validar uma regra. Em piloto, pode ser testar na próxima ocorrência e registrar onde ainda foi necessário recorrer ao fluxo anterior. Registre como proposta até haver acordo.

Junto ao roteiro, entregue uma **cola de até cinco linhas** e diga quais detalhes específicos daquele projeto guardar para perguntas. Corte cronologia de implementação, siglas e tour de funcionalidades sempre que tomarem o lugar da decisão. Se o gestor perguntar pela tecnologia, explique o que ela permitiu fazer e em que situação outra escolha funcionaria melhor.

## Ensaiar a conversa

Assuma o papel de solicitante ou gestor conforme o pedido. Se ambos participarem, comece pelo solicitante. Identifique quem fala e apresente uma objeção plausível. Espere a resposta do usuário. Nunca escreva a resposta por ele antes da tentativa. Se a pessoa pedir uma simulação contínua, guarde o feedback até o fim.

Na prática guiada, depois de cada resposta, aponte uma frase que funcionou e o motivo, um ajuste com efeito para aquele ouvinte e uma versão mais curta que preserve os fatos. Convide a refazer a resposta se o ponto continuar aberto. Aumente a dificuldade conforme a conversa. Quando a resposta admitir incerteza, avalie se o usuário explicou como resolveria a dúvida. Termine indicando o que já convence, o que ainda impede adoção e uma fala para treinar novamente.

Escolha perguntas a partir do projeto. Exemplos ilustrativos:

- **Triagem de e-mails, solicitante.** “Se na mesma mensagem o cliente pedir uma cotação e contestar uma cobrança, o que chega para mim? Como descubro se algo ficou de fora?”
- **Comparação de curvas, solicitante.** “Essa alternativa aparece primeiro, mas o cliente precisa de outro vencimento. Onde vejo se a indicação continua viável?” Descubra como o solicitante define custo-benefício e quais condições mudam sua escolha.
- **Gestor.** “O que você decidiu por conta própria, que alternativa considerou e o que a orientação da área mudou?” Se menciona rapidez, pergunte o que ficou pronto naquele prazo e o que continua pendente.

## Princípios de comunicação

Aplique *Ideias que colam*, de Chip e Dan Heath, escolhendo um caso concreto que o público consiga recontar. De *Como fazer amigos e influenciar pessoas*, de Dale Carnegie, traga a escuta e o reconhecimento específico. De *Storytelling com dados*, de Cole Nussbaumer Knaflic, use a ligação entre evidência, público e ação. Esses princípios orientam a preparação. Reserve bibliografia para quando o usuário pedir.

[Chip e Dan Heath](https://heathbrothers.com/books/made-to-stick/) · [Dale Carnegie](https://www.dalecarnegie.com/en/resources/dale-carnegies-secrets-of-success) · [Cole Nussbaumer Knaflic](https://www.storytellingwithdata.com/books)

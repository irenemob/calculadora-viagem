# calculadora-viagem
-> FUNCIONAMENTO DO PROGRAMA :
A calculadora-viagem foi feita como parte da "trilha de python" promovida pela For Code aos novos membros da liga, como forma de exercitar o aprendizado de Python. Este programa funciona recebendo os custos de uma viagem inseridos pelo usuário e, com estes dados, avalia a viabilidade da viagem com base no orçamento, também inserido pelo usuário. O foco é uma viagem para a Europa, com a conversão das diárias da hospedagem fixa em R$ 6.1 para cada Euro. Ele faz essa conversão automaticamente para o usuário para que o custo total, a soma dos inputs de custos, seja todo na moeda principal, Reais. 

Por fim, é mostrando um relatório com o custo total da viagem em Reais, e a sua viabilidade, ou não, com base na diferença entre o custo e o orçamento, que também é mostrada. 
Como adendos, há o encerramento imediato do programa caso hajam números negativos inseridos nos inputs e a condição de viagem inviável caso o número de dias seja 0, além do aviso para valores zerados nos custos, que serão assumidos como cortesias (milhas, presentes, etc) com um aviso ao usuário, caso seja um erro. 

-> INSTRUÇÕES DE USO : 
Para utilizar o programa, basta copiar o link do repositório, entrar no git bash, inserir o comando git clone com o link ao lado, entrar na pasta com o comando cd calculadora-viagem , e executar o programa calculadora_viagem.py 


-> PERGUNTAS TEÓRICAS:
   . Qual a diferença entre os comandos git add . e git commit -m ?
O comando git add "avisa" ao git que houve mudança no código, e manda essa mudança para a "memória" dele. o git commit -m efetivamente aplica essa mudança no repositório, salvando ela no histórico de atualizações, os commits, e permite colocar uma mensagem que nomeie ou explique brevemente a mudança feita. 
   . Para que serve a função input no Python ?
Essa função permite que o programa receba a informação colocada pelo usuário, que será usada como dado para seguir com o código. 
   . Como o git auxilia no desenvolvimento do software em equipe ?
O git permite a colaboração conjunta na alteração de um código, pois ele pode ser aberto e alterado por qualquer pessoa com acesso a ele que o instale. A função dos commits e mensagens evita possíveis corrupções ou simplesmente a "perda" de etapas, pois cada atualização feita por cada usuário é denotada no arquivo do repositório. Assim, os colegas conseguem trabalhar juntos e se ajudarem em possíveis erros ou na implementação de novas ideias com muito mais facilidade. 
 
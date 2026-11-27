# Requisitos

## RF01

O usuário deve ser capaz de gerenciar sessões de chat.

### CT01-01

**Nome:** Criar chat

**Resultado Esperado:** Um novo chat é criado.

**Pré-condições:**

- Usuário deve estar autenticado no sistema.

**Passo a passo:**

1. Acessar tela inicial do Odysseus.
   Resultado esperado: A tela exibe a opção de criar nova sessão de chat.

2. Acionar a opção de criar nova sessão de chat.
   Resultado esperado: O sistema cria uma nova sessão de chat, disponibilizando uma conversa separada das sessões já existentes.

### CT01-02

**Nome:** Deletar um chat

**Resultado Esperado:** O chat selecionado é removido.

**Pré-condições:**

- Usuário deve estar autenticado no sistema;
- Pelo menos uma sessão de chat já deve ter sido criada.

**Passo a passo:**

1. Acessar a tela inicial da aplicação.
   Resultado esperado: A tela deve exibir uma opção de listar os chats.

2. Acessar a listagem de sessões de chat.
   Resultado esperado: Os chats existentes são listados.

3. Escolher um dos chats.
   Resultado esperado: O chat é escolhido.

4. Selecionar opção de excluir o chat.
   Resultado esperado: Uma confirmação de exclusão aparece.

5. Confirmar a operação.
   Resultado esperado: O sistema fornece feedback do chat excluído, que não aparece mais na listagem dos chats.

### CT01-03

**Nome:** Arquivar um chat

**Resultado Esperado:** O chat é arquivado.

**Pré-condições:**

- Usuário deve estar autenticado no sistema;
- Pelo menos uma sessão de chat já deve ter sido criada.

**Passo a passo:**

1. Acessar a tela inicial da aplicação.
   Resultado esperado: A tela deve exibir uma opção de listar os chats.

2. Acessar a listagem das sessões de chat.
   Resultado esperado: Os chats existentes são listados.

3. Escolher um dos chats.
   Resultado esperado: O chat é escolhido.

4. Acessar opção de arquivar a conversa.
   Resultado esperado: O sistema pede uma confirmação de arquivamento.

5. Confirmar o arquivamento.
   Resultado esperado: O sistema oferece feedback da conversa que foi arquivada. A conversa não aparece mais na listagem dos chats.

6. Acessar sessão de conversas arquivadas.
   Resultado esperado: O sistema deve exibir conversa que foi recém-arquivada dentre as conversas arquivadas.

## RF02

O usuário deve ser capaz de interagir com o chat.

### CT02-01

**Nome**: Enviar e receber mensagem

**Dados de entrada**:

- Mensagem: "Olá, como está o tempo hoje?"

**Resultado esperado:** O agente responde à mensagem de forma correspondente, sem apresentar erros.

**Pré-condições**:

- Usuário deve estar autenticado no sistema;
- Agente de IA deve estar configurado e disponível;
- Chat deve estar aberto.

**Passo a passo**:

1. Acessar a interface de um chat.
   Resultado esperado: O sistema mostra mensagens mensagens já enviadas se houver, e um campo para digitar uma mensagem para o chat.

2. Digitar uma mensagem no campo de texto.
   Resultado esperado: A mensagem aparece no campo de texto.

3. Clicar no botão de envio.
   Resultado esperado: A IA fornece uma mensagem de resposta correspondente após certo tempo.

### CT02-02

**Nome**: Enviar mensagem vazia

**Dados de entrada**:

- Mensagem: ""

**Resultado esperado:** O sistema deve impedir o envio da mensagem vazia, sem enviar nada para o agente de IA.

**Pré-condições**:

- Usuário deve estar autenticado no sistema;
- Agente de IA deve estar configurado e disponível;
- Chat deve estar aberto.

### CT02-03

**Nome**: Enviar mensagens consecutivas

**Dados de entrada**:

- Mensagem 1: "Bom dia"
- Mensagem 2: "Como está?"

**Resultado esperado**: O sistema processa as mensagens em sequência.

**Pré-condições**:

- Usuário deve estar autenticado no sistema;
- Agente de IA deve estar configurado e disponível;
- Chat deve estar aberto.

**Passo a passo**:

1. Usuário envia uma mensagem à IA.
   Resultado esperado: A IA processa a mensagem.

2. Aguardar a resposta da IA.
   Resultado esperado: Uma mensagem de resposta aparece.

3. Enviar uma segunda mensagem.
   Resultado esperado: A IA processa a mensagem.

4. Aguardar a resposta.
   Resultado esperado: Uma mensagem de resposta aparece. O processa a segunda mensagem separadamente da primeira, oferecendo respostas que seguem uma sequência cronológica.

**Observações**:

- O caso de teste pode ser executado para várias mensagens, não necessariamente para apenas duas.

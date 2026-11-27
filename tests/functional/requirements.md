# Requisitos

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

**Passo a passo**:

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

# Testes funcionais

Os testes funcionais deste repositório utilizam o Selenium Webdriver. Eles abrem uma janela e automaticamente interagem com o Odysseus. Quando o teste é concluído, a janela é fechada.

Antes de executar os testes funcionais, é esperado que:

1. O Selenium para python esteja instalado.
2. O sistema esteja rodando localmente. Se não estiver, veja as [instruções de setup e execução](../../README.md) do repositório.
3. Já existe um usuário ativo no sistema.
4. As credenciais de um usuário ativo para testes (`ODYSSEUS_TEST_USERNAME`, `ODYSSEUS_TEST_PASSWORD`) estão disponíveis no arquivo .env.

Outras variáveis podem ser definidas no .env também, como o browser, a URL do Odysseus e o timeout esperado para ações com tempo de espera.

```ini
ODYSSEUS_TEST_BASE_URL = http://localhost:7011
ODYSSEUS_TEST_TIMEOUT = 900
ODYSSEUS_TEST_USERNAME = admin
ODYSSEUS_TEST_PASSWORD = adminadmin
ODYSSEUS_TEST_BROWSER = firefox
```

Um arquivo `.env.example` está disponível no diretório raiz, basta seguir o mesmo modelo.

## Requisitos e Casos de teste

Os requisitos e casos de teste estão especificados em `[test cases.md](./test cases.md)`

Os seguintes scripts são referentes ao RF01:

- [archive_chats.py](./archive_chats.py)
- [create_chats.py](./create_chats.py)
- [delete_chats.py](./delete_chats.py)

Os testes em [test_chat_interaction.py](./test_chat_interaction.py) são referentes ao RF02. Esta suíte específica requer pytest para executar.

```bash
pytest -q test_chat_interaction.py
```

# Authentication System scaffold

Projeto scaffold para um sistema de autenticação com FastAPI, Postgres e Redis.

Siga `docker-compose up --build` para iniciar a aplicação, Postgres e Redis.

Importar Postman collection:

- Abra o Postman -> Import -> selecione `Byte_hora_back/postman_collection.json`.
- Defina a variável de ambiente `base_url` para `http://localhost:8000` e rode as requests na ordem: `Auth - Register`, `Auth - Login`, `Auth - Refresh`, `Auth - Logout`.



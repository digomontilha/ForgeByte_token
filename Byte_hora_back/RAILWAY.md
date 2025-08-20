Deploy no Railway

1. Crie um novo projeto no Railway e conecte repositório.
2. Defina variáveis de ambiente (Environment):
   - `DATABASE_URL` (ex.: `postgresql+asyncpg://user:pass@host:5432/db`)
   - `REDIS_URL` (ex.: `redis://:password@host:6379/0`)
   - `JWT_SECRET` (segredo forte)
   - `JWT_ALGORITHM` (opcional, default HS256)
   - `ACCESS_TOKEN_EXPIRE_MINUTES` e `REFRESH_TOKEN_EXPIRE_DAYS` (opcionais)
3. Configure o Deploy: Railway usará `Dockerfile` e a variável `PORT` será passada automaticamente.
4. Variáveis adicionais: `POSTGRES_USER`, `POSTGRES_PASSWORD` se usar um add-on Postgres do Railway.

Observações:
- Garanta que secrets não sejam expostos no repo.
- Se usar RS256, faça upload das chaves privadas/publicas no Railway e aponte para seus caminhos.



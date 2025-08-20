Exemplo simples de cliente JS usando fetch

```js
async function login(email, password) {
  const r = await fetch('/auth/login', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ email, password }) })
  return await r.json()
}
```



# Laboratório: Análise e Correção de SQL Injection (`app.py`)

Registro prático do teste exigido no desafio, executado apenas em banco SQLite local em memória (`:memory:`).

## 1. Código vulnerável (antes)

```python
def login(conn, usuario, senha):
    cursor = conn.cursor()
    query = f"SELECT usuario FROM usuarios WHERE usuario = '{usuario}' AND senha = '{senha}'"
    cursor.execute(query)
    return cursor.fetchone()
```

### Saída observada (vulnerável)

```text
Login válido: ('admin',)
Login inválido: None
Teste SQLi: ('admin',)
```

## 2. Análise AppSec

- **Vulnerabilidade:** SQL Injection (injeção de SQL) causada pela concatenação direta da entrada do usuário na consulta.
- **Como ocorre a exploração em laboratório:** ao informar `admin' --` no campo `usuario`, as aspas fecham a string e `--` comenta o restante da consulta (`AND senha = ...`), permitindo autenticação sem conhecer a senha.
- **Referências:**
  - **MITRE ATT&CK:** `T1190` — *Exploit Public-Facing Application* (caso a aplicação esteja exposta).
  - **OWASP Top 10:** `A03:2021` — *Injection*.
- **Tríade CID afetada:** principalmente **Confidencialidade** e **Integridade** (acesso indevido a contas e possível leitura/alteração de dados).

## 3. Código corrigido (depois)

No arquivo [`../app.py`](../app.py), a consulta foi trocada por **consulta parametrizada** com placeholders `?`, separando o comando SQL dos dados informados pelo usuário:

```python
def login(conn, usuario, senha):
    cursor = conn.cursor()
    query = "SELECT usuario FROM usuarios WHERE usuario = ? AND senha = ?"
    cursor.execute(query, (usuario, senha))
    return cursor.fetchone()
```

### Saída observada (corrigida)

```text
Login válido: ('admin',)
Login inválido: None
Teste SQLi: None
```

*(Nota educacional: em um sistema real de produção, as senhas também nunca devem ser armazenadas em texto puro — devem usar hash com salt, como `bcrypt` ou `argon2`.)*

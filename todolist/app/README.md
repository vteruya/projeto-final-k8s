# TodoList

Aplicação Flask simples para cadastrar, concluir e remover tarefas. Usa SQLite por padrão no desenvolvimento e PostgreSQL quando `DATABASE_URL` é configurada.

## Executar localmente

```powershell
cd todolist/app
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
$env:SECRET_KEY = "chave-local-de-desenvolvimento"
flask --app src.app db upgrade
flask --app src.app run
```

Acesse http://127.0.0.1:5000. O endpoint `/health` verifica a conexão com o banco.

## Executar em contêiner

```sh
docker build -t todolist:local .
docker run --rm -p 5000:5000 -e SECRET_KEY='uma-chave-segura' todolist:local
```

Para PostgreSQL, configure `DATABASE_URL`, por exemplo:
`postgresql+psycopg://usuario:senha@postgres:5432/todolist`.

Antes de iniciar a aplicação em um banco novo, aplique o schema com:

```sh
flask --app src.app db upgrade
```

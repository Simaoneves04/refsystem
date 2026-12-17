from app import create_app
from models import db, User

app = create_app()

# IDs que não devem ser criados
ids_excluidos = {2, 126}

with app.app_context():

    print("A criar utilizadores de 1 a 202...")

    criados = 0
    existentes = 0

    for user_id in range(1, 203):

        if user_id in ids_excluidos:
            print(f"ID {user_id} ignorado (utilizador duplicado).")
            continue

        utilizador = db.session.get(User, user_id)

        if utilizador:
            print(f"ID {user_id} já existe.")
            existentes += 1
            continue

        novo_utilizador = User(id=user_id)

        db.session.add(novo_utilizador)

        try:
            db.session.commit()
            print(f"ID {user_id} criado com sucesso!")
            criados += 1

        except Exception as erro:
            db.session.rollback()
            print(f"Erro ao criar ID {user_id}: {erro}")

    print("\n================================")
    print("       RESUMO DA OPERAÇÃO")
    print("================================")
    print(f"Utilizadores criados: {criados}")
    print(f"Já existentes: {existentes}")
    print(f"IDs excluídos: {sorted(ids_excluidos)}")
    print(f"Total na base de dados: {User.query.count()}")
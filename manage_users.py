from app import create_app
from models import db, User

app = create_app()

with app.app_context():
    user_id = int(input("ID do utilizador a eliminar: "))

    user = db.session.get(User, user_id)

    if user is None:
        print("Utilizador não encontrado.")

    else:
        print(f"Encontrado utilizador com ID: {user.id}")

        confirmar = input("Confirmas a eliminação? (SIM/NÃO): ")

        if confirmar == "SIM":
            db.session.delete(user)

            try:
                db.session.commit()
                print("Utilizador eliminado com sucesso!")

            except Exception as erro:
                db.session.rollback()
                print("Não foi possível eliminar:", erro)

        else:
            print("Operação cancelada.")

from flask import Flask
from models import db
from auth import bp_auth, login_manager
from routes import bp
from config import Config


def create_app():
    app = Flask(__name__)

    # Carregar configurações
    app.config.from_object(Config)

    # Inicializar base de dados
    db.init_app(app)

    # Inicializar sistema de autenticação
    login_manager.init_app(app)

    # Registar Blueprints
    app.register_blueprint(bp_auth, url_prefix='/auth')
    app.register_blueprint(bp)

    # Rota para verificar se a aplicação está ativa
    @app.route('/health')
    def health():
        return {'status': 'ok'}, 200

    # Criar automaticamente todas as tabelas
    # definidas em models.py, caso ainda não existam
    with app.app_context():
        db.create_all()
        print("Base de dados inicializada com sucesso!")

    return app


if __name__ == '__main__':
    app = create_app()

    app.run(
        host='0.0.0.0',
        port=5000,
        debug=True
    )


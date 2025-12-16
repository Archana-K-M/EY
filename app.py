from flask import Flask
from config import Config
from db.mongo import init_mongo
from db.postgres import init_postgres, db

from auth.auth_routes import auth_bp
from routes.chat_routes import chat_bp
from routes.order_routes import order_bp
from routes.payment_routes import payment_bp

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    init_mongo(app)
    init_postgres(app)

    with app.app_context():
        db.create_all()

    # Register blueprints
    app.register_blueprint(auth_bp)
    app.register_blueprint(chat_bp)
    app.register_blueprint(order_bp)
    app.register_blueprint(payment_bp)

    return app

app = create_app()

if __name__ == '__main__':
    app.run(debug=True, port=5000)
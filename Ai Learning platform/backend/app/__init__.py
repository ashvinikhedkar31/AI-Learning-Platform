from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_jwt_extended import JWTManager
from flask_cors import CORS
from flask_migrate import Migrate
from config import Config

db = SQLAlchemy()
jwt = JWTManager()
migrate = Migrate()

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    # Initialize extensions
    db.init_app(app)
    jwt.init_app(app)
    migrate.init_app(app, db)

    FRONTEND_URL = "http://localhost:3000"

    CORS(
        app,
        resources={r"/api/*": {"origins": FRONTEND_URL}},
        supports_credentials=True,
        allow_headers=["Content-Type", "Authorization"],
        methods=["GET", "POST", "PUT", "DELETE", "OPTIONS"]
    )

    # Import blueprints
    from app.routes.auth import auth_bp
    from app.routes.questions import questions_bp
    from app.routes.evaluations import evaluations_bp
    from app.routes.pdf_processing import pdf_bp
    from app.routes.analytics import analytics_bp
    from app.routes.dashboard import dashboard_bp  # ✔️ FIXED

    # Register blueprints
    app.register_blueprint(auth_bp, url_prefix="/api/auth")
    app.register_blueprint(questions_bp, url_prefix="/api/questions")
    app.register_blueprint(evaluations_bp, url_prefix="/api/evaluations")
    app.register_blueprint(pdf_bp, url_prefix="/api/pdf")
    app.register_blueprint(analytics_bp, url_prefix="/api/analytics")
    app.register_blueprint(dashboard_bp, url_prefix="/api/dashboard")  # ✔️ FIXED

    return app

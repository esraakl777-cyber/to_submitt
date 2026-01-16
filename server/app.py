from flask import Flask
from flask_cors import CORS

from config.db_config import get_database_uri
from services.db import init_db, create_all_tables, close_session
from services.error_handlers import register_error_handlers

from routes.health import health_bp
from routes.members import members_bp
from routes.plans import plans_bp
from routes.subscriptions import subscriptions_bp
from routes.payments import payments_bp
from routes.checkins import checkins_bp
from routes.workout_plans import workout_plans_bp
from routes.classes import classes_bp


def create_app() -> Flask:
    app = Flask(__name__)

    # Enable CORS for all routes (allows frontend on port 8000 to access backend)
    CORS(app)

    # DB config - MySQL with PyMySQL (read from config.ini)
    database_uri = get_database_uri()

    # Initialize database
    init_db(database_uri)

    # Create tables
    create_all_tables()

    # Clean up session after each request
    @app.teardown_appcontext
    def shutdown_session(exception=None):
        close_session()

    # error handlers (FitTrackError וכו')
    register_error_handlers(app)

    # Register blueprints (כל ה-API תחת /api)
    app.register_blueprint(health_bp, url_prefix="/api")
    app.register_blueprint(members_bp, url_prefix="/api")
    app.register_blueprint(plans_bp, url_prefix="/api")
    app.register_blueprint(subscriptions_bp, url_prefix="/api")
    app.register_blueprint(payments_bp, url_prefix="/api")
    app.register_blueprint(checkins_bp, url_prefix="/api")
    app.register_blueprint(workout_plans_bp, url_prefix="/api")
    app.register_blueprint(classes_bp, url_prefix="/api")

    return app


app = create_app()

if __name__ == "__main__":
    app.run(debug=True)

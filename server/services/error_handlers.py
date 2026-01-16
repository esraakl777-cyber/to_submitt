from flask import jsonify
from pydantic import ValidationError as PydanticValidationError
from services.exceptions import FitTrackError

def register_error_handlers(app):
    """Register unified JSON error handlers."""
    @app.errorhandler(FitTrackError)
    def handle_fittrack_error(err):
        return jsonify(err.to_dict()), err.status_code

    @app.errorhandler(PydanticValidationError)
    def handle_pydantic_error(err):
        return jsonify({"error": "ValidationError", "details": err.errors()}), 422

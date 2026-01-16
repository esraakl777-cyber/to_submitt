from flask import Blueprint
from http import HTTPStatus

health_bp = Blueprint("health", __name__)

@health_bp.route("/health")
def health():
    return {"status": "ok"}, HTTPStatus.OK

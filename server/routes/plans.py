from flask import Blueprint, request
from http import HTTPStatus
from schemas.plan_schema import PlanCreate
from services.plan_service import PlanService


plans_bp = Blueprint("plans", __name__)
plan_service = PlanService()


@plans_bp.route("/plans", methods=["GET"])
def get_plans():
    plans = plan_service.list_plans()
    return [p.to_dict() for p in plans], HTTPStatus.OK


@plans_bp.route("/plans/<int:plan_id>", methods=["GET"])
def get_single_plan(plan_id: int):
    plan = plan_service.get_plan(plan_id)
    return plan.to_dict(), HTTPStatus.OK


@plans_bp.route("/plans", methods=["POST"])
def post_plan():
    payload = PlanCreate.model_validate(request.get_json(force=True))
    plan = plan_service.create_plan(
        name=payload.name,
        type=payload.type,
        price=payload.price,
        valid_days=payload.valid_days,
        max_entries=payload.max_entries,
    )
    return plan.to_dict(), HTTPStatus.CREATED

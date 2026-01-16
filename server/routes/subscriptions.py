from flask import Blueprint, request, g
from http import HTTPStatus
from schemas.subscription_schema import SubscriptionCreate, FreezeRequest
from services.subscription_service import SubscriptionService
from services.exceptions import ForbiddenError
from utils.auth import login_required


subscriptions_bp = Blueprint("subscriptions", __name__)
subscription_service = SubscriptionService()


@subscriptions_bp.route("/members/<int:member_id>/subscriptions", methods=["GET"])
@login_required
def get_member_subscriptions(member_id: int):
    """Get member subscriptions - Admin, Trainer, or self only."""
    current_user = g.current_user
    
    # Admin and trainer can view any member, members can only view themselves
    if current_user.role not in ['admin', 'trainer'] and current_user.id != member_id:
        raise ForbiddenError("You can only view your own subscriptions")
    
    subs = subscription_service.list_member_subscriptions(member_id)
    return [s.to_dict() for s in subs], HTTPStatus.OK


@subscriptions_bp.route("/members/<int:member_id>/subscriptions", methods=["POST"])
def post_member_subscription(member_id: int):
    payload = SubscriptionCreate.model_validate(request.get_json(force=True))
    sub = subscription_service.create_subscription(member_id=member_id, plan_id=payload.plan_id, start_date_value=payload.start_date)
    return sub.to_dict(), HTTPStatus.CREATED


@subscriptions_bp.route("/subscriptions/<int:subscription_id>", methods=["GET"])
def get_single_subscription(subscription_id: int):
    sub = subscription_service.get_subscription(subscription_id)
    return sub.to_dict(), HTTPStatus.OK


@subscriptions_bp.route("/subscriptions/<int:subscription_id>/freeze", methods=["PATCH"])
def patch_freeze(subscription_id: int):
    payload = FreezeRequest.model_validate(request.get_json(force=True))
    sub = subscription_service.freeze_subscription(subscription_id, payload.days)
    return sub.to_dict(), HTTPStatus.OK


@subscriptions_bp.route("/subscriptions/<int:subscription_id>/unfreeze", methods=["PATCH"])
def patch_unfreeze(subscription_id: int):
    sub = subscription_service.unfreeze_subscription(subscription_id)
    return sub.to_dict(), HTTPStatus.OK


@subscriptions_bp.route("/members/<int:member_id>/subscription-status", methods=["GET"])
def get_subscription_status(member_id: int):
    status = subscription_service.subscription_status_for_member(member_id)
    return status, HTTPStatus.OK

from flask import Blueprint, request, g
from http import HTTPStatus
from schemas.class_schema import ClassCreate
from schemas.session_schema import SessionCreate
from services.class_service import ClassService
from services.session_service import SessionService
from services.waiting_list_service import WaitingListService
from utils.auth import require_role


classes_bp = Blueprint("classes", __name__)
class_service = ClassService()
session_service = SessionService()
waiting_list_service = WaitingListService()


@classes_bp.route("/classes", methods=["GET"])
def get_classes():
    classes = class_service.list_classes()
    return [c.to_dict(include_stats=True) for c in classes], HTTPStatus.OK


@classes_bp.route("/classes", methods=["POST"])
@require_role('trainer', 'admin')
def post_class():
    """Create gym class with OOP permission check.
    
    Uses Trainer.can_create_classes() to validate trainer permissions.
    Admins can bypass trainer-specific checks.
    """
    payload = ClassCreate.model_validate(request.get_json(force=True))
    
    # Pass trainer_id if current user is a trainer (for OOP permission check)
    trainer_id = g.current_user.id if g.current_user.role == 'trainer' else None
    
    gym_class = class_service.create_class(
        title=payload.title,
        instructor=payload.instructor,
        start_time=payload.start_time,
        duration_minutes=payload.duration_minutes,
        capacity=payload.capacity,
        trainer_id=trainer_id
    )
    
    # Include creator display name in response
    result = gym_class.to_dict(include_stats=True)
    result['created_by'] = g.current_user.get_display_name()
    return result, HTTPStatus.CREATED


@classes_bp.route("/classes/<int:class_id>", methods=["GET"])
def get_one_class(class_id: int):
    gym_class = class_service.get_class(class_id)
    return gym_class.to_dict(include_stats=True), HTTPStatus.OK


@classes_bp.route("/classes/<int:class_id>/sessions", methods=["POST"])
def post_session(class_id: int):
    payload = SessionCreate.model_validate(request.get_json(force=True))
    s = session_service.register_member_to_class(class_id=class_id, member_id=payload.member_id)
    return s.to_dict(), HTTPStatus.CREATED


@classes_bp.route("/classes/<int:class_id>/sessions/<int:member_id>", methods=["DELETE"])
def delete_session(class_id: int, member_id: int):
    s = session_service.cancel_registration(class_id=class_id, member_id=member_id)
    return s.to_dict(), HTTPStatus.OK


@classes_bp.route("/classes/<int:class_id>/participants", methods=["GET"])
def get_class_participants(class_id: int):
    members = session_service.get_participants(class_id=class_id)
    return [m.to_dict() for m in members], HTTPStatus.OK


@classes_bp.route("/classes/<int:class_id>/stats", methods=["GET"])
def get_stats(class_id: int):
    return session_service.get_class_stats(class_id=class_id), HTTPStatus.OK


@classes_bp.route("/classes/<int:class_id>/waitlist", methods=["GET"])
def get_waitlist(class_id: int):
    """Get waiting list for a class."""
    entries = waiting_list_service.get_waitlist(class_id)
    return [e.to_dict() for e in entries], HTTPStatus.OK


@classes_bp.route("/classes/<int:class_id>/waitlist", methods=["POST"])
def post_waitlist(class_id: int):
    """Add member to waiting list."""
    payload = SessionCreate.model_validate(request.get_json(force=True))
    entry = waiting_list_service.add_to_waitlist(class_id=class_id, member_id=payload.member_id)
    return entry.to_dict(), HTTPStatus.CREATED


@classes_bp.route("/classes/<int:class_id>/waitlist/<int:member_id>", methods=["DELETE"])
def delete_waitlist(class_id: int, member_id: int):
    """Remove member from waiting list."""
    waiting_list_service.remove_from_waitlist(class_id=class_id, member_id=member_id)
    return {"message": "Removed from waiting list"}, HTTPStatus.OK

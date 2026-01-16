from flask import Blueprint, request, g
from http import HTTPStatus
from schemas.member_schema import MemberCreate, MemberUpdate
from services.member_service import MemberService
from services.exceptions import ForbiddenError
from utils.auth import login_required, require_role
from models.admin import Admin

members_bp = Blueprint("members", __name__)
member_service = MemberService()

@members_bp.route("/members", methods=["GET"])
@login_required
def get_members():
    """List all members - Admin and Trainer only."""
    current_user = g.current_user
    if current_user.role not in ['admin', 'trainer']:
        raise ForbiddenError("Only admins and trainers can view member list")
    
    members = member_service.list_members()
    result = [m.to_dict() for m in members]
    
    # Include requester info using OOP method
    return {
        'members': result,
        'requested_by': current_user.get_display_name()
    }, HTTPStatus.OK

@members_bp.route("/members", methods=["POST"])
@require_role('admin')
def post_member():
    """Create member with OOP permission check.
    
    Uses Admin.can_manage_members() to validate admin permissions.
    """
    # USE OOP METHOD: Admin.can_manage_members() checks permissions
    admin = g.current_user
    if isinstance(admin, Admin) and not admin.can_manage_members():
        raise ForbiddenError(
            f"Admin '{admin.get_display_name()}' does not have permission to manage members. "
            f"Access level: {admin.access_level}"
        )
    
    payload = MemberCreate.model_validate(request.get_json(force=True))
    member = member_service.create_member(
        full_name=payload.full_name,
        email=payload.email,
        phone=payload.phone,
        national_id=payload.national_id,
        password=payload.password
    )
    
    result = member.to_dict()
    result['created_by'] = admin.get_display_name()
    return result, HTTPStatus.CREATED

@members_bp.route("/members/<int:member_id>", methods=["GET"])
@login_required
def get_member_by_id(member_id: int):
    """Get member details - Admin, Trainer, or self only."""
    current_user = g.current_user
    
    # Admin and trainer can view any member, members can only view themselves
    if current_user.role not in ['admin', 'trainer'] and current_user.id != member_id:
        raise ForbiddenError("You can only view your own profile")
    
    member = member_service.get_member(member_id)
    result = member.to_dict()
    # USE OOP METHOD: get_display_name() demonstrates polymorphism
    result['display_name'] = member.get_display_name()
    return result, HTTPStatus.OK

@members_bp.route("/members/<int:member_id>", methods=["PUT"])
@require_role('admin')
def put_member(member_id: int):
    """Update member with OOP permission check.
    
    Uses Admin.can_manage_members() to validate admin permissions.
    """
    # USE OOP METHOD: Admin.can_manage_members() checks permissions
    admin = g.current_user
    if isinstance(admin, Admin) and not admin.can_manage_members():
        raise ForbiddenError(
            f"Admin '{admin.get_display_name()}' does not have permission to manage members. "
            f"Access level: {admin.access_level}"
        )
    
    payload = MemberUpdate.model_validate(request.get_json(force=True))
    member = member_service.update_member(
        member_id=member_id,
        full_name=payload.full_name,
        email=payload.email,
        phone=payload.phone,
        status=payload.status
    )
    
    result = member.to_dict()
    result['updated_by'] = admin.get_display_name()
    return result, HTTPStatus.OK

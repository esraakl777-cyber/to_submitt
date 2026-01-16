from flask import Blueprint, request, g
from http import HTTPStatus

from services.checkin_service import CheckinService
from services.exceptions import FitTrackError, ForbiddenError
from utils.auth import login_required, require_role

checkins_bp = Blueprint("checkins", __name__)
checkin_service = CheckinService()


@checkins_bp.route("/checkins", methods=["POST"])
@require_role('member')
def post_checkin():
    """Check-in member to gym.
    
    Only MEMBER role can create check-ins (self-service check-in).
    Reuses existing checkin_service.checkin_member() business logic.
    """
    data = request.get_json(force=True) or {}
    member_id = data.get("member_id")

    if not member_id:
        raise FitTrackError("member_id is required")

    checkin = checkin_service.checkin_member(int(member_id))
    return checkin.to_dict(), HTTPStatus.CREATED


@checkins_bp.route("/checkins", methods=["GET"])
@require_role('reception', 'admin')
def get_checkins():
    """Get checkins - RECEPTION only.
    

    Only RECEPTION role can view check-in records.
    This allows front desk staff to monitor gym attendance.
    """
    member_id = request.args.get("member_id", type=int)
    items = checkin_service.list_checkins(member_id=member_id)
    return [c.to_dict() for c in items], HTTPStatus.OK

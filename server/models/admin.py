from sqlalchemy import Column, Integer, String, ForeignKey
from models.user import User


class Admin(User):
    """
    Admin model using joined-table inheritance from User.
    Admin-specific data is stored in 'admins' table.
    Common fields are inherited from 'users' table.
    """
    __tablename__ = "admins"

    # Primary key that references users.id
    id = Column(Integer, ForeignKey("users.id"), primary_key=True)
    
    # Admin-specific fields
    password_hash = Column(String(255), nullable=False)
    access_level = Column(String(50), nullable=False, default="limited")  # "full", "limited", "readonly"

    # Configure polymorphic inheritance
    __mapper_args__ = {
        "polymorphic_identity": "admin",
    }

    # Override parent method to demonstrate polymorphism
    def can_login(self) -> bool:
        """
        Admins can login if active.
        Overrides User.can_login() with admin-specific logic.
        """
        return self.is_active()

    def get_display_name(self) -> str:
        """
        Override to show admin with access level.
        Demonstrates polymorphism - different behavior than User/Member/Trainer.
        """
        return f"{self.full_name} ({self.role.upper()}: {self.access_level.upper()})"

    # Admin-specific methods
    def has_full_access(self) -> bool:
        """Check if admin has full system access."""
        return self.is_active() and self.access_level == "full"

    def can_manage_members(self) -> bool:
        """Admin-specific permission to manage members."""
        return self.is_active() and self.access_level in ["full", "limited"]

    def can_manage_trainers(self) -> bool:
        """Admin-specific permission to manage trainers."""
        return self.has_full_access()

    def can_manage_payments(self) -> bool:
        """Admin-specific permission to manage payments."""
        return self.has_full_access()

    def can_view_reports(self) -> bool:
        """Admin-specific permission to view reports."""
        return self.is_active()  # All active admins can view reports

    def can_manage_system_settings(self) -> bool:
        """Admin-specific permission to manage system settings."""
        return self.has_full_access()

    # Override to_dict to include admin-specific fields
    def to_dict(self):
        """Extends parent to_dict with admin-specific fields."""
        base_dict = super().to_dict()
        base_dict.update({
            "access_level": self.access_level,
        })
        return base_dict

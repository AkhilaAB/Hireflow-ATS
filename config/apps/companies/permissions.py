from rest_framework.permissions import BasePermission, SAFE_METHODS


class IsRecruiterOrAdmin(BasePermission):
    """
    Admin and Recruiter can create/update/delete.
    Everyone who is authenticated can view.
    """
    def has_permission(self, request, view):
        if request.method in SAFE_METHODS:
            return request.user.is_authenticated
        return (
            request.user.is_authenticated
            and request.user.role in ["ADMIN", "RECRUITER"]
        )


class IsCompanyOwnerOrAdmin(BasePermission):
    def has_object_permission(self, request, view, obj):

        if request.method in SAFE_METHODS:
            return True

        if request.user.role == "ADMIN":
            return True

        return obj.created_by == request.user
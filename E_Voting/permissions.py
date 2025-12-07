from rest_framework.permissions import BasePermission, SAFE_METHODS

class IsAdminOrReadOnly(BasePermission):
    """
    Custom permission to only allow admin users to edit objects.
    Everyone else can only read.
    """
    def has_permission(self, request, view):
        if request.method in SAFE_METHODS:
            return True
        
        return request.user.is_staff
    
class IsVoter(BasePermission):
    """
    Custom permission to only allow authenticated voters to access certain views.
    """
    def has_permission(self, request, view):
        return request.user.is_authenticated and hasattr(request.user, "nin")
    
class HasNotVoted(BasePermission):
    """
    Custom permission to ensure a voter has not already voted in a specific election.
    """
    def has_permission(self, request, view, election_id):
        voter = request.user
        if not voter.is_authenticated:
            return False
        
        from .models import Vote
        has_voted = Vote.objects.filter(voter=voter, election_id=election_id).exists()
        return not has_voted
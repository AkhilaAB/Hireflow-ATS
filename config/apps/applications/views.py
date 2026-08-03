from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from rest_framework.exceptions import PermissionDenied

from .models import Application
from .serializers import ApplicationSerializer


class ApplicationViewSet(viewsets.ModelViewSet):

    serializer_class = ApplicationSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        user = self.request.user
        if user.role == "ADMIN":
            return Application.objects.all()

        elif user.role == "RECRUITER":
            return Application.objects.filter(job__company__created_by=user)

        return Application.objects.filter(candidate=user)

    def perform_create(self, serializer):
        if self.request.user.role != "CANDIDATE":
            raise PermissionDenied("Only candidates can apply for jobs.")
        serializer.save(candidate=self.request.user)
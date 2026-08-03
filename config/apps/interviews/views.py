from rest_framework.permissions import IsAuthenticated
from rest_framework.viewsets import ModelViewSet

from .models import Interview
from .serializers import InterviewSerializer

class InterviewViewSet(ModelViewSet):
    serializer_class = InterviewSerializer
    permission_classes = [IsAuthenticated]

    queryset = Interview.objects.select_related(
        "application",
        "application__candidate",
        "application__job",
    )

    def get_queryset(self):
        user = self.request.user

        if user.role == "ADMIN":
            return self.queryset

        if user.role == "RECRUITER":
            return self.queryset.filter(
                application__job__company__created_by=user
            )

        return self.queryset.filter(
            application__candidate=user
        )

    def perform_create(self, serializer):
        serializer.save(interviewer=self.request.user)

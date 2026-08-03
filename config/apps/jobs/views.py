from django_filters.rest_framework import DjangoFilterBackend
from rest_framework import filters, viewsets
from rest_framework.exceptions import PermissionDenied

from .models import Job
from .permissions import IsRecruiterOrAdmin
from .serializers import JobSerializer
from apps.companies.models import Company

class JobViewSet(viewsets.ModelViewSet):

    queryset = Job.objects.select_related("company","created_by",).all()

    serializer_class = JobSerializer
    permission_classes = [IsRecruiterOrAdmin]

    filter_backends = [
        DjangoFilterBackend,
        filters.SearchFilter,
        filters.OrderingFilter,
    ]
    search_fields = ["title","company__name","location",]
    filterset_fields = ["status","job_type","company",]
    ordering_fields = ["created_at","salary_min","salary_max",]

    def perform_create(self, serializer):
        company = serializer.validated_data["company"]

        if (
            self.request.user.role == "RECRUITER"
            and company.created_by != self.request.user
        ):
            raise PermissionDenied(
                "You can only create jobs for your own companies."
            )

        serializer.save(created_by=self.request.user)
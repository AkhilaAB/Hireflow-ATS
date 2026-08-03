from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework import filters

from .models import Company
from .serializers import CompanySerializer
from .permissions import IsRecruiterOrAdmin,IsCompanyOwnerOrAdmin
from config.apps.common.pagination import StandardResultsSetPagination


class CompanyViewSet(viewsets.ModelViewSet):
    serializer_class = CompanySerializer
    permission_classes = [IsRecruiterOrAdmin,IsCompanyOwnerOrAdmin]
    pagination_class = StandardResultsSetPagination

    queryset = Company.objects.all().order_by("-created_at")

    filter_backends = [
        DjangoFilterBackend,
        filters.SearchFilter,
        filters.OrderingFilter,
    ]
    search_fields = ["name","email","website",]

    filterset_fields = ["created_by",]

    ordering_fields = ["name","created_at",]

    def perform_create(self, serializer):
        serializer.save(created_by=self.request.user)

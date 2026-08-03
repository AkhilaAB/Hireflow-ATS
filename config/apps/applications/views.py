from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from rest_framework.exceptions import PermissionDenied

from config.apps.common.services.email_service import EmailService

from .models import Application
from .serializers import ApplicationSerializer
from rest_framework.parsers import (MultiPartParser,FormParser,)


class ApplicationViewSet(viewsets.ModelViewSet):

    serializer_class = ApplicationSerializer
    permission_classes = [IsAuthenticated]
    parser_classes = (MultiPartParser,FormParser,)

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
        application=serializer.save(candidate=self.request.user)
        
         # Candidate email
        EmailService.send_html_email(
            subject="Application Submitted",
            template_name="emails/application_received.html",
            context={
                "candidate_name": application.candidate.first_name,
                "company": application.job.company.name,
                "job_title": application.job.title,
                "applied_date": application.applied_at,
            },
            recipients=[application.candidate.email],
        )

    def perform_update(self, serializer):

        application = serializer.save()

        EmailService.send_html_email(
            subject="Application Status Updated",
            template_name="emails/application_status_update.html",
            context={
                "candidate_name": application.candidate.first_name,
                "company": application.job.company.name,
                "job_title": application.job.title,
                "status": application.get_status_display(),
                "recruiter_notes": application.recruiter_notes,
            },
            recipients=[application.candidate.email],
        )
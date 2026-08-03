from django.conf import settings
from django.db import models
from django.core.validators import FileExtensionValidator

from apps.jobs.models import Job


class Application(models.Model):

    class Status(models.TextChoices):
        APPLIED = "APPLIED", "Applied"
        SHORTLISTED = "SHORTLISTED", "Shortlisted"
        INTERVIEW = "INTERVIEW", "Interview"
        OFFERED = "OFFERED", "Offered"
        HIRED = "HIRED", "Hired"
        REJECTED = "REJECTED", "Rejected"

    job = models.ForeignKey(Job,on_delete=models.CASCADE,related_name="applications",)
    candidate = models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.CASCADE,related_name="applications",)
    resume = models.FileField(upload_to="resumes/",validators=[FileExtensionValidator(allowed_extensions=["pdf", "doc", "docx"])],)
    cover_letter = models.TextField(blank=True)
    status = models.CharField(max_length=20,choices=Status.choices,default=Status.APPLIED,)
    recruiter_notes = models.TextField(blank=True)
    applied_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        unique_together = ("job", "candidate")

    def __str__(self):
        return f"{self.candidate.email} - {self.job.title}"
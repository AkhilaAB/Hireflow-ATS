from django.conf import settings
from django.db import models
from apps.applications.models import Application


class Interview(models.Model):

    class Status(models.TextChoices):
        SCHEDULED = "SCHEDULED", "Scheduled"
        COMPLETED = "COMPLETED", "Completed"
        CANCELLED = "CANCELLED", "Cancelled"
        RESCHEDULED = "RESCHEDULED", "Rescheduled"

    application = models.OneToOneField(Application,on_delete=models.CASCADE,related_name="interview",)
    interviewer = models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.CASCADE,related_name="interviews",)
    interview_date = models.DateField()
    interview_time = models.TimeField()
    meeting_link = models.URLField(blank=True)
    feedback = models.TextField(blank=True)
    rating = models.PositiveSmallIntegerField(null=True,blank=True,)
    status = models.CharField(max_length=20,choices=Status.choices,default=Status.SCHEDULED,)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return (f"{self.application.job.title} - "f"{self.application.candidate.email}")
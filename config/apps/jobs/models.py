from django.conf import settings
from django.db import models

from apps.companies.models import Company


class Job(models.Model):

    class JobType(models.TextChoices):
        FULL_TIME = "FULL_TIME", "Full Time"
        PART_TIME = "PART_TIME", "Part Time"
        CONTRACT = "CONTRACT", "Contract"
        INTERNSHIP = "INTERNSHIP", "Internship"

    class Status(models.TextChoices):
        OPEN = "OPEN", "Open"
        CLOSED = "CLOSED", "Closed"
        DRAFT = "DRAFT", "Draft"

    company = models.ForeignKey(Company,on_delete=models.CASCADE,related_name="jobs",)
    title = models.CharField(max_length=255)
    description = models.TextField()
    location = models.CharField(max_length=255)
    salary_min = models.DecimalField(max_digits=10,decimal_places=2,null=True,blank=True,)
    salary_max = models.DecimalField(max_digits=10,decimal_places=2,null=True,blank=True,)
    experience = models.PositiveIntegerField(help_text="Years of experience")
    job_type = models.CharField(max_length=20,choices=JobType.choices,)
    status = models.CharField(max_length=20,choices=Status.choices,default=Status.OPEN,)
    created_by = models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.CASCADE,)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title

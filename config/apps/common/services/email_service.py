from django.conf import settings
from django.core.mail import EmailMultiAlternatives
from django.template.loader import render_to_string


class EmailService:

    @staticmethod
    def send_html_email(
        subject,
        template_name,
        context,
        recipients,
    ):

        html_content = render_to_string(
            template_name,
            context,
        )

        email = EmailMultiAlternatives(
            subject=subject,
            body="Please view this email in HTML.",
            from_email=settings.DEFAULT_FROM_EMAIL,
            to=recipients,
        )

        email.attach_alternative(
            html_content,
            "text/html",
        )

        email.send()
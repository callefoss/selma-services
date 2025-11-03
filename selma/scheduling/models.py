from django.db import models
from django.utils.translation import gettext_lazy as _

# Create your models here.


class ServiceSession(models.Model):
    """
    Object representing actual clean effort
    """
    service_datetime = models.DateTimeField()
    delivered = models.BooleanField(default=False)
    comments = models.CharField(max_length=1024, null=True)

    # Indicates if session is deferred (Clean bank)
    deferred = models.BooleanField(default=False)
    # Entrepreneur doing the cleaning
    entrepreneur = models.ForeignKey('users.User', on_delete=models.CASCADE, null=False, blank=False)
    # Billing info for session
    billing = models.BooleanField(default=False)
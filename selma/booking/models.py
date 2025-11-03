import uuid
from django.db import models
from django.utils.translation import gettext_lazy as _
from datetime import datetime, timedelta
import pytz

# Create your models here.


class ServiceRequest(models.Model):
    """
    Object representing a sales meeting and agreement
    """
    status_choices = {
        # TODO:  Complete this with multi language
        ('RQ', _('Requested')),
        ('CF', _('Customer Confirmed')),
        ('DL', _('Delivered')),
    }

    #: id security purpose instead of integer
    id = models.UUIDField(default=uuid.uuid4,
                          primary_key=True,
                          unique=True)

    created_datetime = models.DateTimeField(auto_now_add=True,
                                            verbose_name=_('Upload date time'))

    modified_datetime = models.DateTimeField(auto_now=True,
                                             verbose_name=_('Upload modified date time'))

    published = models.BooleanField(verbose_name=_('Published'), default=False)

    # What type of service
    service_type = models.CharField(max_length=20)

    # Planned frequency
    frequency = models.CharField(max_length=20)

    # Date for initial meeting
    request_datetime = models.DateTimeField()

    # Date for actual recurring
    recurring_datetime = models.DateTimeField(null=True)

    # Square Meters
    size = models.FloatField()

    # Scheduled effort in hours
    hours = models.FloatField()

    # Extra features
    clean_extras = models.CharField(max_length=20, null=True)

    pets = models.BooleanField(verbose_name=_('Pets'), default=False)

    # Per session price including VAT and RUT
    gross_price_per_session = models.FloatField(default=0)
    vat_per_session = models.FloatField(default=0)
    rut_per_session = models.FloatField(default=0)

    monthly_vat_amt = models.FloatField(default=0)
    monthly_rut_amt = models.FloatField(default=0)
    # Monthly invoice amount from Selma to customer excluding VAT and RUT
    net_customer_inv_amt = models.FloatField(default=0)

    # Monthly Entrepreneur Gross Invoice amount excluding VAT
    gross_sup_inv_amt = models.FloatField(default=0)

    # Customer discount
    discount = models.FloatField(default=0)

    # Logged in customer
    customer = models.OneToOneField('users.UserDetails', on_delete=models.CASCADE, null=True)

    # Entrepreneur doing the sales meeting most likely the one doing future cleaning as well
    entrepreneur = models.ForeignKey('users.User', on_delete=models.CASCADE, null=True, blank=True)

    # Customer details
    first_name = models.CharField(max_length=30)
    last_name = models.CharField(max_length=40)
    address = models.CharField(max_length=40)
    floor = models.CharField(max_length=10, null=True, blank=True)
    code = models.CharField(max_length=10, null=True, blank=True)
    city = models.CharField(max_length=40)
    zip = models.CharField(max_length=40)
    email = models.EmailField()
    phone = models.CharField(max_length=40)
    reference = models.CharField(max_length=40)
    org_number = models.CharField(max_length=40, null=True)
    vat_number = models.CharField(max_length=40, null=True)

    status = models.CharField(max_length=2, choices=status_choices)

    # Recurring cleaning sessions if a successful sales meeting
    service_session = models.ForeignKey('scheduling.ServiceSession', on_delete=models.CASCADE, null=True, blank=True)

    @property
    def expired(self):
        today = datetime.now(tz=pytz.utc)
        difference = today - self.created_datetime
        return difference >= timedelta(days=2)





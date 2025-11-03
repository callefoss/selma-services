from django.db import models
from django.utils.translation import gettext_lazy as _

# Create your models here.


class CustomerBillingHeader(models.Model):
    """
    Model representing a customer invoice header which is sent to ERP for invoicing
    """
    invoice_date = models.DateField()

    created_datetime = models.DateTimeField(auto_now_add=True,
                                            verbose_name=_('Upload date time'))

    modified_datetime = models.DateTimeField(auto_now=True,
                                             verbose_name=_('Upload modified date time'))

    reference = models.CharField(max_length=24, verbose_name=_('Billing reference'))

    # Indicating Actual or Credit Note
    type = models.CharField(max_length=4, default='INVC')

    gross_amount = models.FloatField()
    rut_amount = models.FloatField()
    vat_amount = models.FloatField()
    net_amount = models.FloatField()


class CustomerBillingLine(models.Model):

    billing_header = models.ForeignKey('billing.CustomerBillingHeader', on_delete=models.CASCADE)
    unit_amount = models.FloatField()
    units = models.FloatField()
    description = models.CharField(max_length=128)


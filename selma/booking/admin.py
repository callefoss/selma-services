from django.contrib import admin

# Register your models here.
from selma.booking.models import ServiceRequest


@admin.register(ServiceRequest)
class ServiceRequestAdmin(admin.ModelAdmin):
    list_display = ('first_name', 'last_name', 'address', 'phone', 'email', 'city', )

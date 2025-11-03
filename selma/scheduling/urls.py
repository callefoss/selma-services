from django.urls import path
from django.views.generic import TemplateView
from .views import calendar
app_name = "scheduling"

urlpatterns = [
    # path("", TemplateView.as_view(template_name="404.html")),
    path("calendar/", calendar, name="calendar")
]
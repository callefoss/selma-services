from django.urls import path
from django.views.generic import TemplateView
from  .views import ContactFormView

app_name = "core"

urlpatterns = [
    path("", TemplateView.as_view(template_name="pages/home.html"), name="home"),
    path("about/", TemplateView.as_view(template_name="pages/about.html"), name="about"),
    path("contact/", ContactFormView.as_view(), name="contact"),
    path("thanks/", TemplateView.as_view(template_name="pages/thanks.html"), name="thanks")
]

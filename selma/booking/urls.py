from django.urls import path
from .views import zip_results_view, booking_view, summary_view, calendar_view, checkout_view, confirmation_view

app_name = "booking"

urlpatterns = [

    path("booking/", booking_view, name="book"),
    path("checkout/", checkout_view, name="checkout"),
    path("confirmation/<slug:pk>", confirmation_view, name="confirmation"),

]

htmx_partials = [
    path("zip/", zip_results_view, name="search-zip"),
    path("summary/", summary_view, name="summary"),
    path("calendar/", calendar_view, name="calendar"),
    path("calendar/<str:d>/", calendar_view, name="calendar"),

]

urlpatterns += htmx_partials
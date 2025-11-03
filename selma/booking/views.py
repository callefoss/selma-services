import httpx
import json
from django.shortcuts import render
import random
import string
from django.views.generic import View, FormView, DetailView
from django.urls import reverse_lazy, reverse
from django.shortcuts import render
from .utils import price_calculation, generate_calendar_objects, generate_half_hour_intervals, datetime_from_form
from datetime import datetime, timedelta
from .forms import BookingForm, CheckOutForm
from .models import ServiceRequest
from selma.booking.utils import send_confirmation_email

# Create your views here.


class BookingView(View):
    """
    View rendering the main page of the booking page
    """
    def get(self, request, *args, **kwargs):

        city = request.GET.get('city', '')
        zip_code = request.GET.get('zip_code', '')
        service_selection = request.GET.get('service_selection', None)

        context = {
            'service_selection': service_selection,
            'stage': 'booking',
            'zip': zip_code,
            'city': city,
        }
        return render(request, template_name="booking/booking.html", context=context)


booking_view = BookingView.as_view()


class CheckoutView(FormView):
    """
    View rendering the checkout page
    """
    template_name = 'booking/checkout.html'
    form_class = CheckOutForm
    schedule_id = None

    def form_valid(self, form):
        self.schedule_id = create_booking(form)
        return super().form_valid(form)

    def get_success_url(self, **kwargs):
        return reverse_lazy('booking:confirmation', kwargs={'pk': self.schedule_id})

    def form_invalid(self, form):
        return super().form_invalid(form)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        city = self.request.POST.get('city', '')
        zip_code = self.request.POST.get('zip', '')
        service_selection = self.request.POST.get('service_input', None)
        frequency = self.request.POST.get('frequency_input', None)
        context['city'] = city
        context['zip'] = zip_code
        context['service_selection'] = service_selection
        context['frequency'] = frequency
        context['size'] = self.request.POST.get('size', None)
        context['start_date'] = self.request.POST.get('d', None)
        context['start_time'] = self.request.POST.get('t', None)

        print(context)

        return context


checkout_view = CheckoutView.as_view()


class ConfirmationView(DetailView):
    """
    View rendering the confirmation page
    """

    model = ServiceRequest
    template_name = "booking/confirmation.html"


confirmation_view = ConfirmationView.as_view()


def create_booking(form):
    """
    Function creating the booking from the checkout page
    :param form:
    :return:
    """
    form_data = form.cleaned_data
    r = form_data['request_datetime']
    form_data.pop('request_datetime', None)
    sr = ServiceRequest(**form_data)

    sr.request_datetime = datetime_from_form(r)
    sr.reference = generate_random_string()
    pricing = pricing_data(form_data['service_type'], form_data['frequency'], form_data['size'])
    sr.hours = pricing['hours']
    sr.monthly_rut_amt = pricing['monthly_cost_rut']
    sr.monthly_vat_amt = pricing['monthly_cost_vat']
    sr.net_customer_inv_amt = pricing['monthly_cost_rut_vat']
    sr.gross_price_per_session = pricing['monthly_cost_gross']
    sr.save()
    send_confirmation_email(form_data["email"],
                            form_data["first_name"],
                            (form_data["address"], form_data["city"]),
                            datetime_from_form(r))
    return sr.id


def pricing_data(service_type, frequency, size, extras=None):
    return price_calculation(service_type, frequency=frequency, size=size)


def generate_random_string(length=8):
    characters = string.ascii_letters + string.digits
    return ''.join(random.choice(characters) for _ in range(length))


def zip_results_view(request):
    """
    Partials view returing the zip and city when the users searchs on the front page
    :param request:
    :return:
    """
    data = request.GET['q']
    PAPAPI = "378f6be1163127495b4d16f8458e8ed0277dd97b"
    url = 'https://api.papapi.se/lite/?query=' + data + '&format=json&apikey=' + PAPAPI
    if len(data) == 5:
        results = httpx.get(url)
        decoded = json.loads(results.content.decode('utf8'))
        zip_code = decoded.get("results")[0]["postal_code"]
        city = decoded.get("results")[0]["city"]
        context = {
            'zip_results': [{
                'zip_code': zip_code,
                'city': city
            }]
        }
    else:
        return render(request, template_name="booking/partials/zip_results.html", context=None)
    return render(request, template_name="booking/partials/zip_results.html", context=context)


def summary_view(request):
    """
    Partials view updating the summary view with updated pricing oob-swap
    :param request:
    :return:
    """
    size = 50
    service_type = request.GET.get('service_input', None)
    frequency = request.GET.get('frequency_input', None)
    size = request.GET.get('size_input', None)
    price_data = price_calculation(service_type, frequency=frequency, size=size)
    context = {
        'occasion_cost_rut_vat': price_data['occasion_cost_rut_vat'],
        'hourly_rate_rut_vat': price_data['hourly_rate_rut_vat'],
        'monthly_cost_rut_vat': price_data['monthly_cost_rut_vat'],
        'discount': '10%'
    }
    return render(request, template_name='booking/partials/summary.html', context=context)


def calendar_view(request, d=None):
    date_format = "%Y-%m-%d"
    if d is not None:
        date_object = datetime.strptime(d, date_format)
        back_date_object = date_object - timedelta(days=7)
        objects = generate_calendar_objects(date_object)
    else:
        back_date_object = datetime.today() - timedelta(days=7)
        objects = generate_calendar_objects()
    hour_objects = generate_half_hour_intervals()
    context = {
        'back_date': back_date_object.strftime(date_format),
        'first_date': objects[0],
        'middle_date': objects[1:-1],
        'last_date': objects[-1],
        'l1_first': hour_objects[0],
        'l1_middle': hour_objects[1:9],
        'l1_last': hour_objects[9],
        'l2_first': hour_objects[10],
        'l2_middle': hour_objects[11:19],
        'l2_last': hour_objects[19],
        'l3_first': hour_objects[20],
        'l3_middle': hour_objects[21:26],
        'l3_last': hour_objects[26],
    }
    return render(request, template_name='booking/partials/calendar.html', context=context)

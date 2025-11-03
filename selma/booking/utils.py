import datetime as dt
from datetime import timedelta
import locale
from selma.users.utils import render_email


def price_calculation(service_type, frequency, size, is_discount=False):

    size_bucket = 20  # sqm buckets for price increase
    discount_factor = 0.9
    min_effort_size = 40  # 40sqm as miminum effort
    minimum_hours_effort = 2
    effort_per_additional_bucket = 1
    rut = 0.5
    vat = 1.25
    size = int(size)

    hourly_rate = price_per_hour(frequency, service_type)
    additional_sqm_buckets = int((size - min_effort_size) / size_bucket)
    hours = minimum_hours_effort + (effort_per_additional_bucket * additional_sqm_buckets)
    cost_per_occasion = hours * hourly_rate
    hourly_rate = hourly_rate

    effort = {
        'monthly_cost_rut_vat': cost_per_occasion * rut * vat * occasions_per_month(frequency) * discount_factor,
        'monthly_cost_gross': cost_per_occasion,
        'monthly_cost_vat': cost_per_occasion * 0.25,
        'monthly_cost_rut': cost_per_occasion * rut,
        'hourly_rate_rut_vat': hourly_rate * vat * rut * discount_factor,
        'occasion_cost_rut_vat': cost_per_occasion * rut * vat * discount_factor,
        'hours': hours,
    }

    return effort


def occasions_per_month(frequency):
    if frequency == 'weekly':
        return 4
    elif frequency == 'bi-weekly':
        return 2
    elif frequency == 'monthly':
        return 1
    else:
        return 0


def price_per_hour(frequency, service_type=None):

    prices = {
        'home': {
            'weekly': 384,
            'bi-weekly': 400,
            'monthly': 416,
        },
        'comprehensive': {
            'weekly': 600,
            'bi-weekly': 600,
            'monthly': 600,
            'once': 600,

        },
        'move': {
            'weekly': 600,
            'bi-weekly': 600,
            'monthly': 600,
            'once': 600,
        }
    }
    if service_type is None or service_type == '':
        return 0
    return prices[service_type][frequency]


def generate_calendar_objects(start_date=None):
    today = dt.datetime.today()

    if start_date is None:
        start_date = today - timedelta(days=1)

    num_dates = 7
    dates = []

    #: TODO implement available capacity
    locale.setlocale(locale.LC_TIME, 'sv_SE.UTF-8')
    for i in range(num_dates):
        future_date = start_date + timedelta(days=i)
        date_object = {
            'date': future_date.strftime('%Y-%m-%d'),
            'date_display': future_date.strftime('%d %b'),
            'day': future_date.strftime('%a'),
            'past': future_date <= today
        }
        dates.append(date_object)
    locale.setlocale(locale.LC_TIME, '')
    return dates


def generate_half_hour_intervals():
    start_time = dt.datetime.strptime('07:00', '%H:%M')
    end_time = dt.datetime.strptime('20:00', '%H:%M')
    half_hour_intervals = []

    current_time = start_time
    while current_time <= end_time:
        half_hour_intervals.append(current_time.strftime('%H:%M'))
        current_time += timedelta(minutes=30)

    return half_hour_intervals


def swedish_datetime_string(date_time):
    # Set the locale to Swedish
    locale.setlocale(locale.LC_TIME, 'sv_SE.UTF-8')

    # Format the datetime object using Swedish locale
    swedish_date_time = date_time.strftime('%A %d %B %Y %H:%M:%S')

    # Reset the locale back to the default
    locale.setlocale(locale.LC_TIME, '')

    return swedish_date_time


def datetime_from_form(form_date):
    # TODO: Fix so that one does not book back in time
    date_format = "%Y %d %b-%H:%M"
    today = dt.datetime.today()
    current_year = today.year

    locale.setlocale(locale.LC_TIME, 'sv_SE.UTF-8')
    # Try to set the date with current year
    str_dt = str(current_year) + ' ' + form_date
    n = dt.datetime.strptime(str_dt, date_format)
    # Check if date is in the past, if yes add a year
    if today > n:
        print("Replacing year")
        t = n.replace(year=current_year + 1)
        locale.setlocale(locale.LC_TIME, '')
        return t

    # Reset the locale back to the default
    locale.setlocale(locale.LC_TIME, '')
    return n


def send_confirmation_email(email, name=None, address=None, time=None):
    template_prefix = 'users/emails/booking_conf'
    context = {'name': name, 'address': address[0], 'city': address[1], 'time': time}
    subject = 'Selma Services - Bekräftelse'
    msg = render_email(subject, template_prefix, (email, "info@selmaservices.se"), context)
    msg.send()


def send_contact_email(**kwargs):
    template_prefix = 'users/emails/contact_email'
    context = {'name': kwargs['first_name'] + '' + kwargs['last_name'],
               'email': kwargs['email'], 'company': kwargs['company'],
               'message': kwargs['message']}
    subject = 'Selma Services - Företagskontakt'
    msg = render_email(subject, template_prefix, ("info@selmaservices.se", ), context)
    msg.send()

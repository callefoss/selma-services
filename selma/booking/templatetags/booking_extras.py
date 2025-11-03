from django import template
import locale

register = template.Library()


@register.filter(name='service_description')
def service_description(service):
    t = {
        'home': 'Hemstäd',
        'move': 'Flyttstäd',
        'comprehensive': 'Storstäd',
    }
    return t[service]


@register.filter(name='frequency_description')
def frequency_description(frequency):
    f = {
        'weekly': 'Veckovis',
        'monthly': 'Månadsvis',
        'bi-weekly': 'Varannan vecka'
    }
    if frequency is not None:
        return f[frequency]
    else:
        return None


@register.filter(name="local_dt")
def local_df(date_time):
    locale.setlocale(locale.LC_TIME, 'sv_SE.UTF-8')

    # Format the datetime object using Swedish locale
    swedish_date_time = date_time.strftime('%A %d %B %Y %H:%M:%S')

    # Reset the locale back to the default
    locale.setlocale(locale.LC_TIME, '')

    return swedish_date_time
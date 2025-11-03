from django.core.mail import EmailMessage, EmailMultiAlternatives
from django.template.exceptions import TemplateDoesNotExist
from django.template.loader import render_to_string
from django.conf import settings


def render_email(subject, template_prefix, to_email, context, from_email=None):
    """
    Renders a template to an Email object.

    Check if a html version of the template exists, if so
    attaches that as an alternative.
    """

    from_email = from_email or settings.DEFAULT_FROM_EMAIL

    bodies = {}
    for ext in ['html', 'txt']:
        try:
            template_name = '{0}.{1}'.format(template_prefix, ext)
            bodies[ext] = render_to_string(template_name,
                                           context).strip()
        except TemplateDoesNotExist:
            pass

    if not bodies:
        raise TemplateDoesNotExist

    if 'txt' in bodies:
        msg = EmailMultiAlternatives(subject,
                                     bodies['txt'],
                                     from_email,
                                     to_email)
        if 'html' in bodies:
            msg.attach_alternative(bodies['html'], 'text/html')
    else:
        msg = EmailMessage(subject,
                           bodies['html'],
                           from_email,
                           to_email)
        msg.content_subtype = 'html'
    return msg
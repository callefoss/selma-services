from django import forms
from selma.booking.utils import send_contact_email


class ContactForm(forms.Form):
    first_name = forms.CharField()
    last_name = forms.CharField()
    company = forms.CharField()
    email = forms.CharField()
    message = forms.CharField()

    def send_email(self):
        # send email using the self.cleaned_data dictionary
        print(self.cleaned_data)
        send_contact_email(**self.cleaned_data)
        pass

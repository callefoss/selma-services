from django import forms


class BookingForm(forms.Form):
    frequency_input = forms.CharField()
    service_input = forms.CharField()
    size = forms.CharField()
    pets = forms.CharField()


class CheckOutForm(forms.Form):
    first_name = forms.CharField(label="Your name", max_length=50)
    last_name = forms.CharField(label="Your name", max_length=50)
    email = forms.CharField(label="Your name", max_length=50)
    address = forms.CharField(label="Your name", max_length=70)
    city = forms.CharField(max_length=50)
    floor = forms.CharField(required=False)
    code = forms.CharField(required=False)
    phone = forms.CharField(label="Your name", max_length=50)
    request_datetime = forms.CharField()
    frequency = forms.CharField()
    service_type = forms.CharField()
    size = forms.CharField()
    pets = forms.CharField()
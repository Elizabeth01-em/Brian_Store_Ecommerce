from django import forms

from .models import Order


class OrderCreateForm(forms.ModelForm):
    class Meta:
        model = Order
        fields = ["first_name", "last_name", "email", "phone", "address", "city"]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Add Tailwind CSS classes to the form widgets
        for field in self.fields:
            self.fields[field].widget.attrs.update(
                {
                    "class": "w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-indigo-500",
                }
            )


class ContactForm(forms.Form):
    name = forms.CharField(max_length=100)
    email = forms.EmailField()
    subject = forms.CharField(max_length=100)
    message = forms.CharField(widget=forms.Textarea)

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Add Tailwind CSS classes to the form widgets
        self.fields["name"].widget.attrs.update(
            {"class": "form-input", "placeholder": "Your Name"}
        )
        self.fields["email"].widget.attrs.update(
            {"class": "form-input", "placeholder": "Your Email"}
        )
        self.fields["subject"].widget.attrs.update(
            {"class": "form-input", "placeholder": "Subject"}
        )
        self.fields["message"].widget.attrs.update(
            {"class": "form-input h-32", "placeholder": "Your Message"}
        )

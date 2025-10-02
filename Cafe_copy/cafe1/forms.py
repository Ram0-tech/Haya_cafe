from django import forms
from .models import Contact, Reservation, User
from django.contrib.auth.forms import UserCreationForm


class SignupForm(UserCreationForm):
    class Meta:
        model = User
        fields = ['username', 'password1', 'password2', 'email', 'phone']


class LoginForm(forms.Form):
    username = forms.CharField(max_length=100)
    password = forms.CharField(widget=forms.PasswordInput)


class ReservationForm(forms.ModelForm):
    reservation_datetime = forms.DateTimeField(
        widget=forms.DateTimeInput(attrs={
            'type': 'datetime-local',
            'class': 'form-control',
            'placeholder': 'Select date and time'
        }),
        input_formats=['%Y-%m-%dT%H:%M']
    )

    number_of_people = forms.ChoiceField(
        choices=[(i, str(i)) for i in range(1, 21)],
        widget=forms.Select(attrs={
            'class': 'form-control'
        })
    )

    class Meta:
        model = Reservation
        fields = ['name', 'number_of_people', 'reservation_datetime']
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Your name'
            }),
        }


class ContactForm(forms.ModelForm):
    class Meta:
        model = Contact
        fields = ['name','email','message']
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Your Name'
            }),
            'email': forms.EmailInput(attrs={
                'class': 'form-control',
                'placeholder': 'Email'
            }),
            'message': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'Message',
                'rows': 6
            }),
        }


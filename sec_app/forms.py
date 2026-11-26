from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import MyUser, Request

class MyRegistrationForm(UserCreationForm):
    class Meta(UserCreationForm.Meta):
        model = MyUser
        fields = ("username", "phone")

class RequestForm(forms.ModelForm):
    class Meta:
        model = Request
        fields = ['service', 'comment']
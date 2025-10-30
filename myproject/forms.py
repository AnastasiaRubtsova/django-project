from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import AdvUser, Ticket, Question

class CreationUser(UserCreationForm):
    class Meta:
        model = AdvUser
        fields = ('username', 'email', 'password1', 'password2')

class AvatarUploadForm(forms.ModelForm):
    class Meta:
        model = AdvUser
        fields = ['avatar']

class TicketForm(forms.ModelForm):
    questions = forms.ModelMultipleChoiceField(
        queryset=Question.objects.all(),
        widget=forms.CheckboxSelectMultiple,
        required=False
    )

    class Meta:
        model = Ticket
        fields = ['number', 'questions']

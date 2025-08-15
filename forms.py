from django import forms
from .models import Email
class form(forms.ModelForm):
  class Meta:
    model = Email
    fields = ['email']
  def __str__(self):
      return self.email
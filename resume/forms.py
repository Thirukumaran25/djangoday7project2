from .models import Resume
from django import forms


class ResumeUploadForm(forms.ModelForm):
    class Meta:
        model = Resume
        fields =['name','email','file']

        
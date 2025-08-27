from django.db import models
from django.core.exceptions import ValidationError
import os

# Create your models here.

def validate_file_extension(value):
    ext=os.path.splitext(value.name)[1]
    valid_extensions=['.pdf', '.doc', 'docx']
    if not ext.lower() in valid_extensions:
        raise ValidationError('Unsupported file extension. Only .pdf, .doc, and .docx are allowed.')
    

class Resume(models.Model):
    name=models.CharField(max_length=100)
    email=models.EmailField()
    file=models.FileField(upload_to='resume/', validators=[validate_file_extension])

    def __str__(self):
        return self.name
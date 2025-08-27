from django.shortcuts import render,redirect
from .models import Resume
from .forms import ResumeUploadForm

# Create your views here.

def uploadresume(request):
    if request.method=='POST':
        form=ResumeUploadForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('resume_list')
    else:
        form=ResumeUploadForm()
    return render(request, 'resume_form.html', {'form':form})


def resume_list(request):
    resumes=Resume.objects.all()
    return render(request, 'resume_list.html', {'resumes':resumes})
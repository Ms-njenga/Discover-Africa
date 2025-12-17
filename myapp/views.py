from django.shortcuts import render, redirect
from .models import Contact

from myapp.models import Contact


# Create your views here.
def index(request):
    return render(request, 'index.html')


def contact(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        message = request.POST.get('message')

        Contact.objects.create(
            name=name,
            email=email,
            message=message
        )

        return redirect('contact')  # or 'index'

    # ✅ This MUST always exist
    return render(request, 'contact.html')

def destination(request):
    return render(request, 'destination.html')


def experience(request):
    return render(request, 'experience.html')
def about (request):
    return render(request, 'about.html')




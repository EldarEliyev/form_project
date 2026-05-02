from django.shortcuts import render, redirect
from .forms import ContactForm
from .models import ContactMessage

def contact_view(request):
    if request.method == "POST":
        form = ContactForm(request.POST)
        if form.is_valid():
            data = form.cleaned_data
            ContactMessage.objects.create(
                name=data['name'], 
                email=data['email'], 
                message=data['message']
            )
            return redirect('contact_success')
    else:
        form = ContactForm()

    return render(request, "contacts/contact.html", {"form": form})

def success_view(request):
    return render(request, "contacts/success.html")
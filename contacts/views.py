from django.shortcuts import render, get_object_or_404, redirect
from django.http import HttpResponse
from .forms import ContactForm

from contacts.models import Contact

def contacts_list(request):
    return render(request, "contacts/contacts_list.html",
                  {"contacts": Contact.objects.all()})
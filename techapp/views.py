from django.shortcuts import render, redirect

from techapp.utils import get_user_info
from techapp.forms import ContactMessageForm


def home_page_view(request):

    ip, os, browser = get_user_info(request)

    print(ip, os, browser)

    context = {
        "browser_title": "home Page"
    }

    return render(request=request, template_name="techapp/home.html", context=context)


def contact_page_view(request):
    if request.method == "POST":
        form = ContactMessageForm(request.POST)
        if form.is_valid():
            obj = form.save(commit=False)
            ip, os, browser = get_user_info(request)
            obj.ip_address = ip
            obj.operating_system = os
            obj.browser = browser
            obj.save()
            return redirect("contact_page")  # or wherever
    else:
        form = ContactMessageForm()

    context = {
        "browser_title": "Contact Page",
        "form": form
    }

    return render(request=request, template_name="techapp/contact.html", context=context)
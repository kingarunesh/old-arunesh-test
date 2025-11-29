from django.shortcuts import render, redirect

from techapp.utils import get_user_info
from techapp.forms import ContactMessageForm


#SECTION :              home
def home_page_view(request):

    context = {
        "browser_title": "home Page"
    }

    return render(request=request, template_name="techapp/home.html", context=context)


#SECTION :              contact
def contact_page_view(request):
    if request.method == "POST":
        form = ContactMessageForm(request.POST)
        if form.is_valid():
            obj = form.save(commit=False)

            #! Auto system data
            ip, os, browser = get_user_info(request)
            obj.ip_address = ip
            obj.operating_system = os
            obj.browser = browser

            #! Admin fields must stay empty (IMPORTANT)
            # obj.is_reviewed = False
            # obj.contact_with_customer = False
            # obj.lead_status = "new"
            # obj.is_interested = False
            # obj.team_notes = None
            # obj.contacted_at = None
            # obj.assigned_to = None

            obj.save()
            return redirect("contact_page")  # or wherever
    else:
        form = ContactMessageForm()

    context = {
        "browser_title": "Contact Page",
        "form": form
    }

    return render(request=request, template_name="techapp/contact.html", context=context)


#SECTION :              about
def about_page_view(request):
    context = {
        "browser_title": "About"
    }
    return render(request=request, template_name="techapp/about.html", context=context)

#SECTION :              services
def services_page_view(request):
    context = {
        "browser_title": "services"
    }
    return render(request=request, template_name="techapp/services.html", context=context)


#SECTION :              Careers / Jobs
def career_job_page_view(request):
    context = {
        "browser_title": "Careers | Jobs"
    }
    return render(request=request, template_name="techapp/career_job.html", context=context)

#SECTION :              Privacy Policy
def privacy_policy_page_view(request):
    context = {
        "browser_title": "Privacy Policy"
    }
    return render(request=request, template_name="techapp/privacy_policy.html", context=context)

#SECTION :              Terms & Conditions
def terms_conditions_page_view(request):
    context = {
        "browser_title": "Terms & Conditions"
    }
    return render(request=request, template_name="techapp/terms_conditions.html", context=context)
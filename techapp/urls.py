from django.urls import path

from techapp.views import home_page_view, contact_page_view, about_page_view, services_page_view, career_job_page_view, privacy_policy_page_view, terms_conditions_page_view


urlpatterns = [
    path("", view=home_page_view, name="home_page"),
    path("contact/", view=contact_page_view, name="contact_page"),
    path("about/", view=about_page_view, name="about_page"),
    path("services/", view=services_page_view, name="services_page"),
    path("careers/", view=career_job_page_view, name="career_job_page"),
    path("privacy-policy/", view=privacy_policy_page_view, name="privacy_policy_page"),
    path("terms-conditions/", view=terms_conditions_page_view, name="terms_conditions_page"),
]

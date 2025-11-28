from django.urls import path

from techapp.views import home_page_view, contact_page_view


urlpatterns = [
    path("", view=home_page_view, name="home_page"),
    path("contact/", view=contact_page_view, name="contact_page"),
]

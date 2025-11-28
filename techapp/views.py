from django.shortcuts import render, HttpResponse

from techapp.utils import get_user_info


def home_page_view(request):

    ip, os, browser = get_user_info(request)

    print(ip, os, browser)

    return HttpResponse("Done")
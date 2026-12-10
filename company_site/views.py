import requests
from django.shortcuts import render
from rest_framework.response import Response as DRFResponse
from rest_framework.decorators import api_view

from company.auth_views import login_required_memory


@login_required_memory
def home(request):
    return render(request, 'home.html')

def news(request, _=None):
    return render(request, 'news.html', {'subpath': _})

@api_view(['GET'])
def api_news(request, _=None):
    items = [
        {
            'id': 1,
            'title': "Karina's Empire Update",
            'description': 'News feed connected to Django REST API.',
        }
    ]
    return DRFResponse(items)

def management(request, _=None):
    return render(request, 'management.html', {'subpath': _})

def about(request, _=None):
    return render(request, 'about.html', {'subpath': _})

def contacts(request, _=None):
    return render(request, 'contacts.html', {'subpath': _})
from email.policy import default
from xml.etree.ElementInclude import include

from django.conf.urls.static import static
from django.urls import path, include
from django.views import defaults as default_views
from django.contrib import admin

from company.auth_views import login_view, register_view, logout_view
from company.views import index, catalog_view
from . import views, settings

urlpatterns = [
    path('',               views.home,        name='home'),
    path('news/',          views.news,        name='news'),
    path('api/news/',      views.api_news,    name='api_news'),
    path('management/',    views.management,  name='management'),
    path('about/',         views.about,       name='about'),
    path("login/",         login_view,        name="login"),
    path("register/",      register_view,     name="register"),
    path("logout/",        logout_view,       name="logout"),
    path("catalog/",       catalog_view,      name="catalog"),

    path('contacts/', include('contacts.urls')),

    path('contact/', include('contacts.urls'), name='contact-alt'),

    path("api/v1/", include("api.urls")),

    path('404/', default_views.page_not_found),
    path('admin/', admin.site.urls),
    path('company/', index, name='company_panel'),

    # сatch-all для кожного розділу (найважливіше — порядок!)
    path('news/<path:_>/',      views.news,       name='news-catchall'),
    path('management/<path:_>/',views.management, name='mgmt-catchall'),
    path('about/<path:_>/',     views.about,      name='about-catchall'),
    path('contacts/<path:_>/',  views.contacts,   name='contacts-catchall'),
    path('contact/<path:_>/',   views.contacts,   name='contact-alt-catchall'),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
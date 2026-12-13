from email.policy import default
from xml.etree.ElementInclude import include

from django.urls import path, include
from django.views import defaults as default_views
from django.contrib import admin

from company.auth_views import login_view, register_view, logout_view
from company.views import index, catalog_view
from . import views

urlpatterns = [
    path("branches/", views.branch_list, name="api-branch-list"),
    path("branches/create/", views.branch_create, name="api-branch-create"),
    path("branches/<int:pk>/", views.branch_detail, name="api-branch-detail"),
    path("branches/<int:pk>/update/", views.branch_update, name="api-branch-update"),
    path("branches/<int:pk>/delete/", views.branch_delete, name="api-branch-delete"),

    path("employees/", views.employee_list, name="api-employee-list"),
    path("employees/create/", views.employee_create, name="api-employee-create"),
    path("employees/<int:pk>/", views.employee_detail, name="api-employee-detail"),
    path("employees/<int:pk>/update/", views.employee_update, name="api-employee-update"),
    path("employees/<int:pk>/delete/", views.employee_delete, name="api-employee-delete"),

    path("news/", views.news_list, name="api-news-list"),
    path("news/create/", views.news_create, name="api-news-create"),
    path("news/<int:pk>/", views.news_detail, name="api-news-detail"),
    path("news/<int:pk>/update/", views.news_update, name="api-news-update"),
    path("news/<int:pk>/delete/", views.news_delete, name="api-news-delete"),

    path("donations/", views.donation_list, name="api-donation-list"),
    path("donations/create/", views.donation_create, name="api-donation-create"),
    path("donations/<int:pk>/", views.donation_detail, name="api-donation-detail"),
    path("donations/<int:pk>/update/", views.donation_update, name="api-donation-update"),
    path("donations/<int:pk>/delete/", views.donation_delete, name="api-donation-delete"),

    path("tasks/", views.task_list, name="api-task-list"),
    path("tasks/create/", views.task_create, name="api-task-create"),
    path("tasks/<int:pk>/", views.task_detail, name="api-task-detail"),
    path("tasks/<int:pk>/update/", views.task_update, name="api-task-update"),
    path("tasks/<int:pk>/delete/", views.task_delete, name="api-task-delete"),]
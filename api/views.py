from django.shortcuts import get_object_or_404
from rest_framework import status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.pagination import PageNumberPagination
from rest_framework.permissions import IsAdminUser
from rest_framework.response import Response
from company.models import Branch, Employee, IceCreamDonation, News, Task

from .serializers import (
    BranchSerializer,
    EmployeeSerializer,
    IceCreamDonationSerializer,
    NewsSerializer,
    TaskSerializer,
)


def _paginate_queryset(queryset, request, page_size=3):
    paginator = PageNumberPagination()
    paginator.page_size = page_size
    page = paginator.paginate_queryset(queryset, request)
    return paginator, page


# =====================================================
# Branches
# =====================================================

@api_view(["GET"])
def branch_list(request):
    queryset = Branch.objects.all()
    paginator, page = _paginate_queryset(queryset, request)
    serializer = BranchSerializer(page, many=True)
    return paginator.get_paginated_response(serializer.data)


@api_view(["GET"])
def branch_detail(request, pk):
    branch = get_object_or_404(Branch, pk=pk)
    serializer = BranchSerializer(branch)
    return Response(serializer.data)


@api_view(["POST"])
@permission_classes([IsAdminUser])
def branch_create(request):
    serializer = BranchSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(["PUT", "PATCH"])
@permission_classes([IsAdminUser])
def branch_update(request, pk):
    branch = get_object_or_404(Branch, pk=pk)
    serializer = BranchSerializer(branch, data=request.data, partial=True)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(["DELETE"])
@permission_classes([IsAdminUser])
def branch_delete(request, pk):
    branch = get_object_or_404(Branch, pk=pk)
    branch.delete()
    return Response(status=status.HTTP_204_NO_CONTENT)


# =====================================================
# Employees
# =====================================================

@api_view(["GET"])
def employee_list(request):
    queryset = Employee.objects.select_related("branch").all()
    paginator, page = _paginate_queryset(queryset, request)
    serializer = EmployeeSerializer(page, many=True)
    return paginator.get_paginated_response(serializer.data)


@api_view(["GET"])
def employee_detail(request, pk):
    employee = get_object_or_404(Employee.objects.select_related("branch"), pk=pk)
    serializer = EmployeeSerializer(employee)
    return Response(serializer.data)


@api_view(["POST"])
@permission_classes([IsAdminUser])
def employee_create(request):
    serializer = EmployeeSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(["PUT", "PATCH"])
@permission_classes([IsAdminUser])
def employee_update(request, pk):
    employee = get_object_or_404(Employee, pk=pk)
    serializer = EmployeeSerializer(employee, data=request.data, partial=True)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(["DELETE"])
@permission_classes([IsAdminUser])
def employee_delete(request, pk):
    employee = get_object_or_404(Employee, pk=pk)
    employee.delete()
    return Response(status=status.HTTP_204_NO_CONTENT)


# =====================================================
# News
# =====================================================

@api_view(["GET"])
def news_list(request):
    queryset = News.objects.select_related("author").all()
    paginator, page = _paginate_queryset(queryset, request)
    serializer = NewsSerializer(page, many=True)
    return paginator.get_paginated_response(serializer.data)


@api_view(["GET"])
def news_detail(request, pk):
    news_item = get_object_or_404(News.objects.select_related("author"), pk=pk)
    serializer = NewsSerializer(news_item)
    return Response(serializer.data)


@api_view(["POST"])
@permission_classes([IsAdminUser])
def news_create(request):
    serializer = NewsSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(["PUT", "PATCH"])
@permission_classes([IsAdminUser])
def news_update(request, pk):
    news_item = get_object_or_404(News, pk=pk)
    serializer = NewsSerializer(news_item, data=request.data, partial=True)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(["DELETE"])
@permission_classes([IsAdminUser])
def news_delete(request, pk):
    news_item = get_object_or_404(News, pk=pk)
    news_item.delete()
    return Response(status=status.HTTP_204_NO_CONTENT)


# =====================================================
# Ice Cream Donations
# =====================================================

@api_view(["GET"])
def donation_list(request):
    queryset = IceCreamDonation.objects.select_related("branch").all()
    paginator, page = _paginate_queryset(queryset, request)
    serializer = IceCreamDonationSerializer(page, many=True)
    return paginator.get_paginated_response(serializer.data)


@api_view(["GET"])
def donation_detail(request, pk):
    donation = get_object_or_404(IceCreamDonation.objects.select_related("branch"), pk=pk)
    serializer = IceCreamDonationSerializer(donation)
    return Response(serializer.data)


@api_view(["POST"])
@permission_classes([IsAdminUser])
def donation_create(request):
    serializer = IceCreamDonationSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(["PUT", "PATCH"])
@permission_classes([IsAdminUser])
def donation_update(request, pk):
    donation = get_object_or_404(IceCreamDonation, pk=pk)
    serializer = IceCreamDonationSerializer(donation, data=request.data, partial=True)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(["DELETE"])
@permission_classes([IsAdminUser])
def donation_delete(request, pk):
    donation = get_object_or_404(IceCreamDonation, pk=pk)
    donation.delete()
    return Response(status=status.HTTP_204_NO_CONTENT)


# =====================================================
# Tasks
# =====================================================

@api_view(["GET"])
def task_list(request):
    queryset = Task.objects.select_related("assignee").all()
    paginator, page = _paginate_queryset(queryset, request)
    serializer = TaskSerializer(page, many=True)
    return paginator.get_paginated_response(serializer.data)


@api_view(["GET"])
def task_detail(request, pk):
    task = get_object_or_404(Task.objects.select_related("assignee"), pk=pk)
    serializer = TaskSerializer(task)
    return Response(serializer.data)


@api_view(["POST"])
@permission_classes([IsAdminUser])
def task_create(request):
    serializer = TaskSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(["PUT", "PATCH"])
@permission_classes([IsAdminUser])
def task_update(request, pk):
    task = get_object_or_404(Task, pk=pk)
    serializer = TaskSerializer(task, data=request.data, partial=True)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(["DELETE"])
@permission_classes([IsAdminUser])
def task_delete(request, pk):
    task = get_object_or_404(Task, pk=pk)
    task.delete()
    return Response(status=status.HTTP_204_NO_CONTENT)

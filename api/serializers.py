from rest_framework import serializers
from company.models import Branch, Employee, IceCreamDonation, News, Task


class BranchSerializer(serializers.ModelSerializer):
    class Meta:
        model = Branch
        fields = [
            "id",
            "name",
            "city",
            "address",
            "opened_year",
            "is_open"
        ]


class EmployeeSerializer(serializers.ModelSerializer):
    class Meta:
        model = Employee
        fields = [
            "id",
            "full_name",
            "position",
            "branch",
            "salary",
            "is_active"
        ]


class NewsSerializer(serializers.ModelSerializer):
    author_name = serializers.CharField(source="author.full_name", read_only=True, default=None)

    class Meta:
        model = News
        fields = [
            "id",
            "title",
            "content",
            "author",
            "author_name",
            "published_at",
            "is_published"
        ]


class IceCreamDonationSerializer(serializers.ModelSerializer):
    class Meta:
        model = IceCreamDonation
        fields = [
            "id",
            "donor_name",
            "amount",
            "ice_cream_flavor",
            "branch",
            "donated_at"
        ]


class TaskSerializer(serializers.ModelSerializer):
    class Meta:
        model = Task
        fields = [
            "id",
            "title",
            "assignee",
            "priority",
            "deadline",
            "is_done"
        ]

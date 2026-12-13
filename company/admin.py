from django.contrib import admin
from django.utils.html import format_html
from .models import Branch, Employee, IceCreamDonation, News, Task


@admin.register(News)
class NewsAdmin(admin.ModelAdmin):
    list_display = ("id", "title", "author", "is_published", "published_at", "image_preview")
    list_filter = ("is_published", "published_at")
    search_fields = ("title", "content")
    readonly_fields = ("image_preview",)

    def image_preview(self, obj):
        if obj.image:
            return format_html(
                '<img src="{}" style="max-height: 60px; border-radius: 6px;" />',
                obj.image.url,
            )
        return "—"

    image_preview.short_description = "Прев'ю"


@admin.register(Branch)
class BranchAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "city", "opened_year", "is_open")
    list_filter = ("city", "is_open")
    search_fields = ("name", "city", "address")


@admin.register(Employee)
class EmployeeAdmin(admin.ModelAdmin):
    list_display = ("id", "full_name", "position", "branch", "salary", "is_active")
    list_filter = ("is_active", "branch")
    search_fields = ("full_name", "position")


@admin.register(IceCreamDonation)
class IceCreamDonationAdmin(admin.ModelAdmin):
    list_display = ("id", "donor_name", "amount", "ice_cream_flavor", "branch", "donated_at")
    list_filter = ("ice_cream_flavor", "branch")
    search_fields = ("donor_name", "ice_cream_flavor")


@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    list_display = ("id", "title", "assignee", "priority", "deadline", "is_done")
    list_filter = ("is_done", "priority")
    search_fields = ("title",)

from django.contrib import admin

from .models import ContactMessage, Experience, Indicator, Publication


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ("name", "organization", "interest", "is_proposal", "received_at")
    list_filter = ("interest", "is_proposal", "received_at")
    search_fields = ("name", "organization", "email", "message")
    readonly_fields = (
        "name", "organization", "role", "email", "phone", "interest",
        "message", "is_proposal", "received_at",
    )

    def has_add_permission(self, request):
        return False


@admin.register(Publication)
class PublicationAdmin(admin.ModelAdmin):
    list_display = ("title", "category", "published", "created_at")
    list_filter = ("category", "published")
    prepopulated_fields = {"slug": ("title",)}
    search_fields = ("title", "summary", "body")


@admin.register(Experience)
class ExperienceAdmin(admin.ModelAdmin):
    list_display = ("title", "organization", "published")
    list_filter = ("published",)
    search_fields = ("title", "organization")


@admin.register(Indicator)
class IndicatorAdmin(admin.ModelAdmin):
    list_display = ("value", "label", "position", "published")
    list_filter = ("published",)


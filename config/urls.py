from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path

admin.site.site_header = "CULTURA ESG — Administração"
admin.site.site_title = "CULTURA ESG"
admin.site.index_title = "Administração do site"

urlpatterns = [
    path("", include("core.urls")),
]
if settings.CULTURA_USE_DATABASE:
    urlpatterns.insert(0, path("admin/", admin.site.urls))
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

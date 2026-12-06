import os

from django.conf import settings
from django.contrib import admin
from django.urls import include, path, re_path
from django.views.static import serve

admin.site.site_header = "Culture by Art: coordinators"
admin.site.site_title = "Culture by Art"

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", include("exhibit.urls")),
]

# Serve uploads and collected static files from Django itself when the host has
# no static file mapping (set SERVE_FILES=1). Fine for event-sized traffic.
if settings.DEBUG or os.environ.get("SERVE_FILES") == "1":
    urlpatterns += [
        re_path(r"^media/(?P<path>.*)$", serve, {"document_root": settings.MEDIA_ROOT}),
    ]
if not settings.DEBUG and os.environ.get("SERVE_FILES") == "1":
    urlpatterns += [
        re_path(r"^static/(?P<path>.*)$", serve, {"document_root": settings.STATIC_ROOT}),
    ]

from django.urls import path

from . import views


app_name = "core"

urlpatterns = [
    path("", views.dashboard, name="dashboard"),
    path("create-template/", views.create_template, name="create_template"),
    path("upload-excel/", views.placeholder_page, {"template": "upload_excel.html"}, name="upload_excel"),
    path("validate-input/", views.placeholder_page, {"template": "validate_input.html"}, name="validate_input"),
    path("rules/", views.rules, name="rules"),
    path("generate/", views.placeholder_page, {"template": "generate.html"}, name="generate"),
    path("preview/", views.preview, name="preview"),
    path("conflict-report/", views.conflict_report, name="conflict_report"),
    path("export/", views.placeholder_page, {"template": "export.html"}, name="export"),
]

from pathlib import Path

from django.conf import settings
from django.core.files import File
from django.shortcuts import redirect, render

from timetable_engine.template_generator import generate_excel_template

from .forms import TemplateGenerationForm
from .models import Conflict, GeneratedTemplate, TimetableRun, UploadedFile


def dashboard(request):
    context = {
        "templates_created": GeneratedTemplate.objects.count(),
        "input_files_uploaded": UploadedFile.objects.count(),
        "timetables_generated": TimetableRun.objects.filter(status="completed").count(),
        "conflicts_found": Conflict.objects.count(),
    }
    return render(request, "dashboard.html", context)


def create_template(request):
    latest_template = GeneratedTemplate.objects.order_by("-created_at").first()

    if request.method == "POST":
        form = TemplateGenerationForm(request.POST)
        if form.is_valid():
            output_dir = Path(settings.MEDIA_ROOT) / "outputs" / "templates"
            output_dir.mkdir(parents=True, exist_ok=True)
            data = form.cleaned_data
            filename = (
                f"time_table_template_sem_{data['semester']}_"
                f"{data['department'].replace(' ', '_').lower()}.xlsx"
            )
            output_path = output_dir / filename
            generate_excel_template(
                output_path=output_path,
                department=data["department"],
                academic_year=data["academic_year"],
                semester=data["semester"],
                blank_rows=data["blank_rows"],
                include_work_hours=data["include_work_hours"],
            )
            GeneratedTemplate.objects.create(
                file=f"outputs/templates/{filename}",
                department=data["department"],
                academic_year=data["academic_year"],
                semester=data["semester"],
            )
            return redirect("core:create_template")
    else:
        form = TemplateGenerationForm()

    return render(
        request,
        "create_template.html",
        {"form": form, "latest_template": latest_template},
    )


def rules(request):
    active_rules = [
        "Same teacher must not be assigned to two different classes at the same time.",
        "Same section must not have two classes at the same time.",
        "Tuesday and Thursday after lunch are reserved for University Minors.",
        "Wednesday reserved slots are for University Electives.",
        "Faculty work-hour limits depend on position.",
        "Lab subjects require 2 continuous hours.",
    ]
    planned_rules = [
        "Lab-room capacity constraints.",
        "OR-Tools based multi-section solver.",
        "PDF export through LibreOffice headless.",
    ]
    return render(request, "rules.html", {"active_rules": active_rules, "planned_rules": planned_rules})


def preview(request):
    sample_timetable = {
        "Monday": ["PS", "ASED", "OOPJ Lab", "OOPJ Lab", "Lunch", "OOPJ", "DL"],
        "Tuesday": ["MADE", "PS", "DL", "OOPJ", "Lunch", "Minors", "Minors"],
        "Wednesday": ["DL Lab", "DL Lab", "PS", "PS", "Lunch", "Electives", "Electives"],
        "Thursday": ["OOPJ", "DL", "ASED Lab", "ASED Lab", "Lunch", "Minors", "Minors"],
        "Friday": ["MADE Lab", "MADE Lab", "ASED", "OOPJ", "Lunch", "-", "-"],
    }
    return render(request, "preview.html", {"sample_timetable": sample_timetable})


def conflict_report(request):
    sample_conflicts = [
        {
            "type": "Faculty Clash",
            "severity": "High",
            "description": "Dr. Priya is assigned to two sections in slot 2 on Monday.",
            "suggestion": "Move one class to an open non-minor slot.",
        },
        {
            "type": "Workload Limit",
            "severity": "Medium",
            "description": "Associate Professor load exceeds the configured weekly limit.",
            "suggestion": "Reassign one tutorial or lab-assistant hour.",
        },
    ]
    return render(request, "conflict_report.html", {"sample_conflicts": sample_conflicts})


def placeholder_page(request, template):
    return render(request, template)


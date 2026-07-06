from django.db import models


class UploadedFile(models.Model):
    STATUS_CHOICES = [
        ("uploaded", "Uploaded"),
        ("validated", "Validated"),
        ("invalid", "Invalid"),
    ]

    file = models.FileField(upload_to="uploads/")
    original_name = models.CharField(max_length=255)
    uploaded_at = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=32, choices=STATUS_CHOICES, default="uploaded")

    def __str__(self):
        return self.original_name


class GeneratedTemplate(models.Model):
    file = models.FileField(upload_to="outputs/templates/")
    created_at = models.DateTimeField(auto_now_add=True)
    department = models.CharField(max_length=120)
    semester = models.CharField(max_length=20)
    academic_year = models.CharField(max_length=20)

    def __str__(self):
        return f"{self.department} - Semester {self.semester}"


class TimetableRun(models.Model):
    STATUS_CHOICES = [
        ("pending", "Pending"),
        ("running", "Running"),
        ("completed", "Completed"),
        ("failed", "Failed"),
    ]

    uploaded_file = models.ForeignKey(
        UploadedFile, on_delete=models.CASCADE, related_name="timetable_runs"
    )
    status = models.CharField(max_length=32, choices=STATUS_CHOICES, default="pending")
    created_at = models.DateTimeField(auto_now_add=True)
    completed_at = models.DateTimeField(null=True, blank=True)
    conflict_count = models.PositiveIntegerField(default=0)
    output_excel = models.FileField(upload_to="outputs/", null=True, blank=True)
    output_pdf = models.FileField(upload_to="outputs/", null=True, blank=True)

    def __str__(self):
        return f"Run {self.pk} - {self.status}"


class Conflict(models.Model):
    timetable_run = models.ForeignKey(
        TimetableRun, on_delete=models.CASCADE, related_name="conflicts"
    )
    conflict_type = models.CharField(max_length=120)
    severity = models.CharField(max_length=40)
    teacher = models.CharField(max_length=120, blank=True)
    section = models.CharField(max_length=80, blank=True)
    day = models.CharField(max_length=20, blank=True)
    slot = models.CharField(max_length=20, blank=True)
    description = models.TextField()
    suggestion = models.TextField(blank=True)

    def __str__(self):
        return f"{self.severity}: {self.conflict_type}"

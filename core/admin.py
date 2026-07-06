from django.contrib import admin

from .models import Conflict, GeneratedTemplate, TimetableRun, UploadedFile


admin.site.register(UploadedFile)
admin.site.register(GeneratedTemplate)
admin.site.register(TimetableRun)
admin.site.register(Conflict)

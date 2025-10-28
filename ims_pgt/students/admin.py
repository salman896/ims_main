from django.contrib import admin
from .models import *

# Register your models here.
admin.site.register(StudentProfile)
admin.site.register(Enrollment)
admin.site.register(BatchProjectAssignment)
admin.site.register(StudentProjectAssignment)
admin.site.register(StudentProjectEvaluationStage)
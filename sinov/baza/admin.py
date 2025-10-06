from django.contrib import admin

from import_export.admin import ImportExportModelAdmin
from .models import Student


@admin.register(Student)
class StudentAdmin(ImportExportModelAdmin):
    ordering = ('id',)
    list_display = ( 'id','FISh', 'seriya','raqami', 'sinf', 'school')
    list_filter = ('sinf',)



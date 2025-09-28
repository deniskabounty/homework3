from django.contrib import admin
from .models import Teacher, Course, Student

@admin.register(Teacher)
class TeacherAdmin(admin.ModelAdmin):
    list_display = ("last_name", "first_name", "email", "phone")
    search_fields = ("first_name", "last_name", "email", "phone", "user__username")
    list_filter = ("date_of_birth",)
    autocomplete_fields = ("user",)

class CourseInline(admin.TabularInline):
    model = Course
    extra = 0
    show_change_link = True

@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ("name", "teacher", "start", "end")
    list_filter = ("teacher", "start", "end")
    search_fields = ("name", "description", "teacher__first_name", "teacher__last_name")
    date_hierarchy = "start"
    autocomplete_fields = ("teacher",)

@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ("last_name", "first_name", "email", "phone")
    search_fields = ("first_name", "last_name", "email", "phone")
    list_filter = ("date_of_birth", "courses")
    filter_horizontal = ("courses",)

from django.contrib import admin
from .models import Question,QuestionOption,Student
# Register your models here.

class QuestionAdmin(admin.ModelAdmin):
    list_display = ('question',)

class QuestionOptionAdmin(admin.ModelAdmin):
    list_display = ('option','is_correct','question')

class StudentAdmin(admin.ModelAdmin):
    list_display = ('username','score','status')

admin.site.register(Question,QuestionAdmin)
admin.site.register(Student,StudentAdmin)
admin.site.register(QuestionOption,QuestionOptionAdmin)
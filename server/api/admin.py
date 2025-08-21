from django.contrib import admin
from .models import Hall, Classroom, Student, Staff,CustomUser,user_details


admin.site.register(Hall)
admin.site.register(Classroom)
admin.site.register(Student)
admin.site.register(Staff)
admin.site.register(CustomUser)
admin.site.register(user_details)
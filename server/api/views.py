from django.shortcuts import render
from . import models
import json
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from .models import Hall, Classroom, Staff, Student, CustomUser,user_details
from rest_framework.decorators import api_view
from rest_framework.response import Response


def get_halls(request):
    if request.method == 'GET':
        data = []
        halls = Hall.objects.all()
        for hall in halls:
            data.append({
             "id": hall.id,
            "hallname": hall.Hallname,
            "capacity": hall.capacity,
            "location": hall.location
            })
        return JsonResponse({
            "message": "Halls ", 
            "data": data
            })

def get_student_by_username(request, username):
    try:
        student = Student.objects.get(first_name=username)
        data = {
            'rollno': student.rollno,
            'first_name': student.first_name,
            'last_name': student.last_name,
            'age': student.age,
            'gender': student.gender,
            'phone': student.phone,
            'date_of_birth': student.date_of_birth,
            'section':student.section,
            'standard':student.standard,
        }
        return JsonResponse(data=data)
    except Student.DoesNotExist:
        return JsonResponse({
         'error': 'Student not found'
        })
def get_staff_by_username(request, username):
    try:
        staff = Staff.objects.get(first_name=username)
        data = {
            'first_name': staff.first_name,
            'last_name': staff.last_name,
            'age': staff.age,
            'gender': staff.gender,
            'designation':staff.designation,
            'subject':staff.subject
        }
        return JsonResponse(data=data)
    except Staff.DoesNotExist:
        return JsonResponse({
         'error': 'not found'
        })
def get_classrooms(request):
    if request.method == 'GET':
        data = []
        classrooms = Classroom.objects.all()
        for cls in classrooms:
            data.append({
                "class_name": cls.class_name,
                "standard": cls.standard,
                "section": cls.section,
            })
        return JsonResponse({
            "message": "Classroom data retrieved", 
            "data": data
            })
def get_user_details(request):
    if request.method == 'GET':
        data = []
        users = user_details.objects.all()
    for user in users:
            data.append({
            "first_name": user.first_name,
            "last_name": user.last_name,
            "user_type": user.user_type,
            })
    return JsonResponse({
            "message": "User details retrieved",
            "data": data
        })

@csrf_exempt
def post_Hall(request):
    if request.method == 'POST':
        data = json.loads(request.body)
        hall = Hall.objects.create(
            Hallname=data.get("Hallname"),
            capacity=data.get("capacity"),
            location=data.get("location")
        )
        return JsonResponse({
            "message": "Hall created", 
            "id": hall.id
            })

@csrf_exempt
def post_student(request):
    if request.method == 'POST':
        data = json.loads(request.body)
        classroom = Classroom.objects.get(id=data.get("classroom_id"))
        stu = Student.objects.create(
            rollno=data.get("rollno"),
            classroom=classroom
        )
        return JsonResponse({
            "message": "Student created successfully",
            "rollno": stu.rollno,
        })

@csrf_exempt
def post_classroom(request):
    if request.method == 'POST':
        data = json.loads(request.body)
        hall = Hall.objects.get(id=data.get("hall_id"))
        cls = Classroom.objects.create(
            class_name=data.get("class_name"),
            standard=data.get("standard"),
            section=data.get("section"),
            Hall=hall
        )
        return JsonResponse({
            "msg": "classroom created",
            "id": cls.id
            })
@csrf_exempt
def post_staff(request):
    if request.method == 'POST':
        data = json.loads(request.body)
        staff = Staff.objects.create(
            subject=data.get("subject")
        )
        return JsonResponse({
            "message": "Staff created successfully",
            "subject": staff.subject
        })
@csrf_exempt
def post_user_details(request):
    if request.method == 'POST':
        data = json.loads(request.body)
        users = user_details.objects.all()
        data_list = []
        for user in users:
            data_list.append({
                "first_name": user.first_name,
                "last_name": user.last_name,
                "user_type": user.user_type,
            })
        return JsonResponse({
            "message": "User details retrieved",
            "data": data_list
        })
@csrf_exempt
def delete_hall(request, pk):
    if request.method == 'DELETE':
        hall = Hall.objects.get(id=pk)
        hall.delete()
        return JsonResponse({
            "message": "Hall deleted successfully"
            })

@csrf_exempt
def delete_classroom(request, pk):
    if request.method == 'DELETE':
        classroom = Classroom.objects.get(id=pk)
        classroom.delete()
        return JsonResponse({
            "message": "Classroom deleted successfully"
            })

@csrf_exempt
def delete_staff(request, pk):
    if request.method == 'DELETE':
        staff = Staff.objects.get(id=pk)
        staff.delete()
        return JsonResponse({
        "message": "Staff deleted successfully"
            })

@csrf_exempt
def delete_student(request, pk):
    if request.method == 'DELETE':
        stu = Student.objects.get(id=pk)
        stu.delete()
        return JsonResponse({
        "message": "Student deleted successfully"
            })
@csrf_exempt
def delete_user_details(request):
    if request.method == 'DELETE':
        data = json.loads(request.body)
        users = user_details.objects.all()
        data_list = []
        for user in users:
            data_list.append({
                "first_name": user.first_name,
                "last_name": user.last_name,
                "user_type": user.user_type,
            })
        return JsonResponse({
            "message": "User details retrieved",
            "data": data_list
        })



@csrf_exempt
def update_hall(request, pk):
    if request.method == 'PUT':
        data = json.loads(request.body)
        hall = Hall.objects.get(id=pk)
        hall.Hallname = data.get("Hallname")
        hall.capacity = data.get("capacity")
        hall.location = data.get("location")
        hall.save()
        return JsonResponse({
        "message": "Hall updated successfully",
          "data": {
                "Hallname": hall.Hallname,
                "capacity": hall.capacity,
                "location": hall.location
            }
        })

@csrf_exempt
def update_student(request, pk):
    if request.method == 'PUT':
        data = json.loads(request.body)
        stu = Student.objects.get(id=pk)
        rollno = data.get("rollno")
        if rollno:
          stu.rollno = rollno
        classroom_id = data.get("classroom")
        if classroom_id:
         classroom = Classroom.objects.get(id=classroom_id)
         stu.classroom = classroom
        stu.save()
        return JsonResponse({
            "message": "Student updated",
            "data": {
             "id": stu.id,
             "rollno": stu.rollno,
            }})
    return JsonResponse({
        "error": "Invalid "
        })


@csrf_exempt
def update_staff(request, pk):
    if request.method == 'PUT':
        data = json.loads(request.body)
        staff = Staff.objects.get(id=pk)
        staff.designation = data.get("designation")
        staff.subject = data.get("subject")
        staff.save()
        return JsonResponse({
            "message": "Staff updated successfully",
            "data": {
                "subject": staff.subject
            }
        })

@csrf_exempt
def update_user_details(request, pk):
    if request.method == 'PUT':
        data = json.loads(request.body)
        user_details.objects.filter(id=pk).update(
            designation=data.get("designation"),
            subject=data.get("subject")
        )
        user = user_details.objects.get(id=pk)
        return JsonResponse({
            "message": "Staff updated successfully",
            "data": {
                "subject": user.subject
            }
        })


        
@api_view(['GET'])
def get_user_roles(request):
    users = CustomUser.objects.all()
    result = []
    print('type - ',users[0].role_type)
    for user in users:
        if user.role_type == 'student':
            role_msg = "This user is a student"
        elif user.role_type == 'teacher':
            role_msg = "This user is a teacher"
        else:
            role_msg = "Unknown"
            print(f"{user.username} - {role_msg}")
        result.append({
            "username": user.username,
            "role": role_msg
        })
        return Response(result)


@api_view(["POST"])
def post_user_role(request):
    data = request.data
    username = data.get("username")
    role = data.get("role")
    user = CustomUser.objects.get(username=username)
    if role == "student":
        classroom = Classroom.objects.first()
        rollno = data.get("rollno")
        student = Student.objects.create(rollno=rollno, classroom=classroom,
                                         )
        return Response({
            "message": "Student created",
            "rollno": student.rollno
        })
    elif role == "teacher":
        staff = Staff.objects.create(designation="Teacher", subject="English")
        return Response({
            "message": "Staff created",
            "subject": staff.subject,
            "designation": staff.designation
        })
    return Response({
    "msg": "Invalid role"
    })
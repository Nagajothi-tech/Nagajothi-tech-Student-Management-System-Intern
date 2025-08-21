from django.db import models
from django.contrib.auth.models import AbstractUser

class user_details(models.Model):
    USER_CHOICES = [
        ('teacher', 'Teacher'),
        ('student', 'Student'),
    ]

    GENDER_CHOICES = [
        ('male', 'Male'),
        ('female', 'Female'),
        ('others', 'Others'),
    ]

    first_name = models.CharField(verbose_name='First Name', help_text='Enter first name', max_length=20, null=True, blank=True)
    last_name = models.CharField(verbose_name='Last Name', help_text='Enter last name', max_length=20, null=True, blank=True)
    age = models.IntegerField(verbose_name='Age', help_text='Enter your age', null=True, blank=True)
    gender = models.CharField(verbose_name='Gender', help_text='Choose your gender', choices=GENDER_CHOICES, max_length=10, null=True, blank=True)
    phone = models.CharField(verbose_name='Phone Number', help_text='Enter phone number', max_length=15, null=True, blank=True)
    address = models.CharField(verbose_name='Address', help_text='Enter address', max_length=100, null=True, blank=True)
    date_of_birth = models.CharField(verbose_name='Date of Birth', help_text='Enter date of birth', max_length=20, null=True, blank=True)
    user_type = models.CharField(verbose_name='User Type', help_text='Enter user type', choices=USER_CHOICES, max_length=10, null=True, blank=True)

    class Meta:
        verbose_name = 'User Detail'

    def str(self):
        return f"{self.first_name} {self.last_name}"

class CustomUser(AbstractUser):
    ROLE_CHOICES = (
        ('student', 'Student'),
        ('teacher', 'Teacher'),
        ('admin', 'Admin'),
    )
    role_type = models.CharField(max_length=20, choices=ROLE_CHOICES)

    def str(self):
        return f"{self.username} - {self.role_type}"


class Hall(models.Model):
    Hallname = models.CharField(verbose_name="Hallname", help_text="Enter hall name", max_length=10)
    capacity = models.CharField(verbose_name="Capacity", help_text="Enter capacity", max_length=10)
    location = models.CharField(verbose_name="Location", help_text="Enter location", max_length=50)

    class Meta:
        verbose_name = 'Hall'

    def str(self):
        return f"{self.Hallname} - {self.location}"


class Classroom(models.Model):
    class_name = models.CharField(verbose_name='Class Name', help_text='Enter class name', max_length=50)
    standard = models.CharField(verbose_name='Standard', help_text='Enter standard', max_length=50)
    section = models.CharField(verbose_name='Section', help_text='Enter section', max_length=50)
    year = models.CharField(verbose_name='Year', help_text='Enter year', max_length=10)
    Hall = models.ForeignKey(Hall, on_delete=models.CASCADE)

    class Meta:
        verbose_name = 'Classroom'

    def str(self):
        return f"{self.class_name} {self.standard} - {self.section}"


class Student(models.Model):
    GENDER_CHOICES = [
        ('male', 'Male'),
        ('female', 'Female'),
        ('others', 'Others')
    ]
    classroom = models.ForeignKey(Classroom, on_delete=models.CASCADE)
    rollno = models.IntegerField(verbose_name="Roll No", help_text='Enter roll number', max_length=10)
    first_name = models.CharField(verbose_name='First Name', help_text='Enter first name', max_length=20, null=True, blank=True)
    last_name = models.CharField(verbose_name='Last Name', help_text='Enter last name', max_length=20, null=True, blank=True)
    age = models.IntegerField(verbose_name='Age', help_text='Enter your age', null=True, blank=True)
    gender = models.CharField(verbose_name='Gender', help_text='Choose your gender', choices=GENDER_CHOICES, max_length=10, null=True, blank=True)
    phone = models.CharField(verbose_name='Phone Number', help_text='Enter phone number', max_length=15, null=True, blank=True)
    standard = models.CharField(verbose_name='Standard', help_text='Enter standard', max_length=50)
    section = models.CharField(verbose_name='Section', help_text='Enter section', max_length=50)
    date_of_birth = models.CharField(verbose_name='Date of Birth', help_text='Enter date of birth', max_length=20, null=True, blank=True)
    
    

   

    class Meta:
        verbose_name = 'Student'

    def str(self):
        return f"Roll No: {self.rollno}"


class Staff(models.Model):
    GENDER_CHOICES = [
        ('male', 'Male'),
        ('female', 'Female'),
        ('others', 'Others')
    ]
    designation = models.CharField(verbose_name="Designation", help_text="Enter designation", max_length=50, null=True, blank=True)
    subject = models.CharField(verbose_name="Subject", help_text="Enter subject", max_length=50, null=True, blank=True)
    first_name = models.CharField(verbose_name='First Name', help_text='Enter first name', max_length=20, null=True, blank=True)
    last_name = models.CharField(verbose_name='Last Name', help_text='Enter last name', max_length=20, null=True, blank=True)
    age = models.IntegerField(verbose_name='Age', help_text='Enter your age', null=True, blank=True)
    gender = models.CharField(verbose_name='Gender', help_text='Choose your gender', choices=GENDER_CHOICES, max_length=10, null=True, blank=True)

    class Meta:
        verbose_name = 'Staff'

    def str(self):
        return f"Designation: {self.designation}"
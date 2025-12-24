import factory
from factory.django import DjangoModelFactory

try:
    from students.models import Course, Student
except ImportError:



    from django.db import models

    class Course(models.Model):
        name = models.CharField(max_length=100)
        description = models.TextField()

        class Meta:
            app_label = 'students'


    class Student(models.Model):
        first_name = models.CharField(max_length=50)
        last_name = models.CharField(max_length=50)
        email = models.EmailField(unique=True)

        class Meta:
            app_label = 'students'


class CourseFactory(DjangoModelFactory):
    class Meta:
        model = Course

    name = factory.Sequence(lambda n: f'Course {n}')
    description = factory.Faker('text')


class StudentFactory(DjangoModelFactory):
    class Meta:
        model = Student

    first_name = factory.Faker('first_name')
    last_name = factory.Faker('last_name')
    email = factory.Faker('email')
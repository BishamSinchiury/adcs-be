from django.db import models


class Course(models.Model):
    # Name of the course (e.g., "Accounting", "Mathematics")
    name = models.CharField(max_length=100)

    # Short description of what the course is about
    description = models.TextField(blank=True, null=True)

    def __str__(self):
        # This is how the object will appear in admin or shell
        return self.name


class Class(models.Model):
    # Name of the class (e.g., "Class 10", "Section A")
    name = models.CharField(max_length=100)

    # One class can have multiple courses
    # ManyToMany means: one class → many courses AND one course → many classes
    courses = models.ManyToManyField(Course, related_name='classes')

    def __str__(self):
        return self.name


class Student(models.Model):
    # Basic student info
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)

    # Email should be unique for each student
    email = models.EmailField(unique=True)

    # A student belongs to one class
    # ForeignKey means: many students → one class
    student_class = models.ForeignKey(
        Class,
        on_delete=models.CASCADE,  # If class is deleted, students are also deleted
        related_name='students'
    )

    # A student can enroll in multiple courses
    # ManyToMany means: one student ↔ many courses
    courses = models.ManyToManyField(Course, related_name='students')

    # Automatically stores when the student was created
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.first_name} {self.last_name}"
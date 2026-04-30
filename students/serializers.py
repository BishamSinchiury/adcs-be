from rest_framework import serializers
from .models import Student, Class, Course


class CourseSerializer(serializers.ModelSerializer):
    class Meta:
        model = Course
        fields = ['id', 'name', 'description']


class ClassSerializer(serializers.ModelSerializer):
    # Read-only: full course objects appear in GET responses
    courses = CourseSerializer(many=True, read_only=True)

    # Write-only: frontend sends a list of course IDs when creating/updating a class
    course_ids = serializers.PrimaryKeyRelatedField(
        queryset=Course.objects.all(),
        source='courses',
        many=True,
        write_only=True,
        required=False
    )

    class Meta:
        model = Class
        fields = ['id', 'name', 'courses', 'course_ids']



class StudentSerializer(serializers.ModelSerializer):
    # Read-only nested representations (for GET responses)
    student_class = ClassSerializer(read_only=True)
    courses = CourseSerializer(many=True, read_only=True)

    # Write-only fields (for POST/PUT - accept IDs)
    # source='student_class' tells DRF to map this field to the student_class FK
    student_class_id = serializers.PrimaryKeyRelatedField(
        queryset=Class.objects.all(),
        source='student_class',
        write_only=True
    )
    course_ids = serializers.PrimaryKeyRelatedField(
        queryset=Course.objects.all(),
        source='courses',
        many=True,
        write_only=True,
        required=False
    )

    class Meta:
        model = Student
        fields = [
            'id',
            'first_name',
            'last_name',
            'email',
            'student_class',      # read (nested object)
            'student_class_id',   # write (just an ID)
            'courses',            # read (list of nested objects)
            'course_ids',         # write (list of IDs)
            'created_at'
        ]
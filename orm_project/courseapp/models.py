from django.db import models

# Create your models from django.db import models

class Course(models.Model):
    course_id = models.IntegerField(primary_key=True)
    course_name = models.CharField(max_length=100)
    instructor_name = models.CharField(max_length=100)
    duration_weeks = models.IntegerField()
    fees = models.IntegerField()
    seats_available = models.IntegerField()

    def __str__(self):
        return self.course_name

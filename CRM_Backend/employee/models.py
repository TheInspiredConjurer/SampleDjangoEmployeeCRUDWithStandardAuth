from django.db import models

# Create your models here.


class Employee(models.Model):
    employee_id = models.BigAutoField(primary_key=True)
    first_name = models.CharField(max_length=256)
    middle_name = models.CharField(max_length=256)
    last_name = models.CharField(max_length=256)
    salary = models.FloatField()

    def __str__(self):
        return f"Employee: {self.employee_id} - {self.first_name} {self.middle_name} {self.last_name}"

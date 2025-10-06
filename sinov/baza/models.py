from django.db import models



class Student(models.Model):
    id = models.AutoField(primary_key=True)
    FISh = models.CharField(max_length=100)
    seriya=models.CharField(max_length=100)
    raqami=models.IntegerField(default=0)
    sinf=models.CharField(max_length=100)
    school=models.CharField(max_length=100)

    def __str__(self):
        return self.FISh
    class Meta:
        verbose_name_plural = 'Student'




from django.shortcuts import render


from .models import Student
def index(request):
    sinf_filter = request.GET.get('sinf', '')
    sinflar = Student.objects.values_list('sinf', flat=True).distinct()

    if sinf_filter:
        students = Student.objects.filter(sinf=sinf_filter)
    else:
        students = Student.objects.all()


    total_students = students.count()
    context={
        'students': students,
        'sinflar': sinflar,
        'total_students': total_students,
        'tanlangan_sinf': sinf_filter
    }

    return render(request, 'index.html',context)

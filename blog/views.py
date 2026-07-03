from django.shortcuts import render,redirect,get_object_or_404
from django.contrib import messages
from .models import Student
from django.contrib.auth.decorators import login_required


# Create your views here.
def home(request):
    return render(request, 'home.html')

@login_required
def about(request):
    context={
        'name':'Nandan Kumar',
        'profession':'Teaching'
        }
    return render(request, 'about.html',context)
def simple_calculator(request):
    num1=""
    num2=""
    operator=""
    result=""
    error_message=""
    if(request.method=="POST"):
        num1=request.POST.get("num1","")
        num2=request.POST.get("num2","")
        operator=request.POST.get("operator","")
        if(operator=="+"):
            result=int(num1)+int(num2)

        elif(operator=="-"):
            result=int(num1)-int(num2)
        elif(operator=="*"):
            result=int(num1)*int(num2)
        elif operator == "/":
         if int(num2) == 0:
          error_message = "Cannot divide by zero"
        else:
           result = int(num1) / int(num2)
        # else:
        #    error_message="Invalid operator"

    context={
        "num1":num1,
        "num2":num2,
        "operator":operator,
        "result":result,
        "error_message":error_message
    }
    return render(request, 'calculator.html',context)

def student_list(request):
    context={
        'students':Student.objects.all()
            }
    return render(request, 'student_list.html',context)
def student_by_rollno(request):
    student = None
    error = None

    if request.method == "POST":
        rollno = request.POST.get("rollno", "").strip()
        if rollno:
            try:
                student = get_object_or_404(Student, rollno=rollno)
            except Exception:
                error = f"No student found with roll number {rollno}"
        else:
            error = "Please enter a roll number."

    context = {
        "student": student,
        "error": error
    }
    return render(request, 'student_by_rollno.html', context)
def add_student(request):
    if(request.method=="POST"):
        # request.POST.get("class")
        name=request.POST.get('name')
        marks=request.POST.get('marks')
        rollno=request.POST.get("rollno")
        doj=request.POST.get("doj")
        profile=request.POST.get("profile")
        if name and marks and rollno:
            try:
                st_class = request.POST.get("class")
                Student.objects.create(
               name=name,
               rollno=rollno,
               st_class=st_class,
               marks=marks,
               doj=doj,
               profile=profile,
)
                # messages.success(request, "✅ Student added successfully!")
                return redirect('student_list')
            except Exception as e:
                messages.error(request, "Error saving data. Please check your input.")

        else:
            messages.error(request,"Required all data")

    return render(request,'add_student.html')


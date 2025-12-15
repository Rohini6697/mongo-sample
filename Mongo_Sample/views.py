from django.shortcuts import redirect, render

from .models import Person

# Create your views here.
def home(request):
    return render(request,'home.html')
def add(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        age = request.POST.get('age')
        # Person.objects.create(name=name,age=age)
        new_person = Person(
            name=name,
            age=int(age)
        )
        new_person.save()
        return redirect('list')
    return render(request,'add.html')
def list(request):
    person = Person.objects.all()
    return render(request,'list.html',{'person':person})
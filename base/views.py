from django.shortcuts import render,redirect
from base.models import Activites


# Create your views here.
#Django  TO-DO App code.
#main page.
def main(request):
    context = {
        "incomplete":Activites.objects.filter(is_completed=False),
        "complete":Activites.objects.filter(is_completed=True)
    }
    return render(request,'main.html',context)

#delete the task.
def trash(request,pk):
    Activites.objects.get(id=pk).delete()
    return redirect('main')

#to make task as done.
def update(request,num):
    obj2 = Activites.objects.get(id=num)
    obj2.is_completed=True
    obj2.save()
    return redirect('main')

#to make task as undone.
def incomplete(request,id):
    task = Activites.objects.get(id=id)
    task.is_completed=False
    task.save()
    return redirect('main')

#to add a new task.
def addTask(request):
    if request.method=='POST':
        data=request.POST['Task']
        Activites.objects.create(Task=data)
        return redirect('main')

#to edit the task.
def edit(request,id):
    record=Activites.objects.get(id=id)
    if request.method=="POST":
        record.Task=request.POST["message"]
        record.save()
        return redirect('main')
    else:
        context={
            "records":record
        }
        return render(request,'edit.html',context)

#------------------------------------- project completed--------------------------------------
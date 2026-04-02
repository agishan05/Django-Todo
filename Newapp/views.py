from django.shortcuts import render, redirect
from .models import User, Todo


def LoginpageResponse(request):
    return render(request, 'index.html')


def RegisterpageResponse(request):
    return render(request, 'register.html')


def SuccesspageResponse(request):
    Username = request.POST['name']
    Password = request.POST['password']
    Confirm = request.POST['confirm']

    
    if Password != Confirm:
        return render(request, 'register.html', {
            'error': 'Passwords do not match'
        })

    User.objects.create(USERNAME=Username, PASSWORD=Password)

    return render(request, 'success.html')


def TodopageResponse(request):

    if request.method == "POST":
        Usern = request.POST['name']
        Passw = request.POST['password']

        try:
            User.objects.get(USERNAME=Usern, PASSWORD=Passw)
            request.session['user'] = Usern  
        except:
            return render(request, 'index.html', {
                'error': 'Invalid User'
            })

    
    if 'user' not in request.session:
        return redirect('login')

    
    tasks = Todo.objects.all()

    pending_count = Todo.objects.filter(is_completed=False).count()

    return render(request, 'Todo.html', {
        'name': request.session['user'],
        'tasks': tasks,
        'pending': pending_count  
    })


def taskpage(request):
    if 'user' not in request.session:
        return redirect('login')

    return render(request, "task.html")


def addtask(request):
    if request.method == "POST":
        task = request.POST.get('task')
        desc = request.POST.get('desc')
        complete = request.POST.get('complete')

        Todo.objects.create(
            task=task,
            description=desc,
            is_completed=True if complete else False
        )

    return redirect('todo')



def delete(request, id):
    Todo.objects.get(id=id).delete()
    return redirect('todo')


def toggle_task(request, id):
    task = Todo.objects.get(id=id)

    task.is_completed = not task.is_completed
    task.save()

    return redirect('todo')



def logout(request):
    request.session.flush()
    return redirect('login')
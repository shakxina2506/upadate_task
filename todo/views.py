from django.shortcuts import render,redirect,get_object_or_404
from .models import Todo
from .forms import TodoForm


def home(request):
 return render(request, 'home.html')

def task(request):
    tasks=Todo.objects.filter(is_active=True)
    return render(request, 'task.html', {'tasks':tasks})


def task_add(request):
    if request.method == "POST":
        form=TodoForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('task')
    else:
        form=TodoForm()
        return render(request, 'task_add.html', {'form':form})



def task_detail(request,pk):
    task = get_object_or_404(Todo, pk=pk)
    context = {'task': task}
    return render(request, 'task_detail.html', context)

def task_update(request,pk):
    task = get_object_or_404(Todo, pk=pk)
    if request.method == 'POST':
        form = TodoForm(request.POST, instance=task)
        if form.is_valid():
            form.save()
            return redirect('task')
    else:
        form = TodoForm(instance=task)
    context = {'form': form}
    return render(request, 'task_update.html', context)


def task_delete(request,pk):
    task = get_object_or_404(Todo, pk=pk)
    if request.method == 'POST':
        task.delete()
        return redirect('task')
    else:
        return render(request, 'task_delete.html')
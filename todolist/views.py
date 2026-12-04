from django.shortcuts import render, redirect, get_object_or_404
from .models import Task


def index(request):
    if request.method == 'POST':
        title = request.POST.get('title', '').strip()
        description = request.POST.get('description', '').strip()
        if title:
            Task.objects.create(title=title, description=description)
        return redirect('index')

    tasks = Task.objects.all()
    return render(request, 'index.html', {'tasks': tasks})


def detail(request, pk):
    task = get_object_or_404(Task, pk=pk)
    return render(request, 'detail.html', {'task': task})


def toggle_task(request, pk):
    task = get_object_or_404(Task, pk=pk)
    if request.method == 'POST':
        task.completed = not task.completed
        task.save()
    return redirect('index')
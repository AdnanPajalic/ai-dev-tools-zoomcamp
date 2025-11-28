from django.shortcuts import get_object_or_404, redirect, render

from .forms import TodoForm
from .models import Todo


def todo_list(request):
    todos = Todo.objects.all()
    form = TodoForm()
    return render(request, "todos/home.html", {"todos": todos, "form": form})


def add_todo(request):
    if request.method == "POST":
        form = TodoForm(request.POST)
        if form.is_valid():
            form.save()
    return redirect("todos:list")


def edit_todo(request, pk):
    todo = get_object_or_404(Todo, pk=pk)
    if request.method == "POST":
        form = TodoForm(request.POST, instance=todo)
        if form.is_valid():
            form.save()
            return redirect("todos:list")
    else:
        form = TodoForm(instance=todo)
    return render(request, "todos/todo_form.html", {"form": form, "todo": todo})


def delete_todo(request, pk):
    todo = get_object_or_404(Todo, pk=pk)
    if request.method == "POST":
        todo.delete()
    return redirect("todos:list")


def toggle_resolved(request, pk):
    todo = get_object_or_404(Todo, pk=pk)
    todo.resolved = not todo.resolved
    todo.save(update_fields=["resolved"])
    return redirect("todos:list")

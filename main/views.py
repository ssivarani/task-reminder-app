from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.models import User
from django.contrib.auth import logout, authenticate, login
from django.contrib.auth.decorators import login_required
from .models import Task, UserStats


def task(request):
    return render(request, "task.html")


# LOGIN
def login_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password)

        if user:
            login(request, user)
            return redirect("logic")
        else:
            return render(request, "login.html", {
                "error": "User not registered or wrong password"
            })

    return render(request, "login.html")


# LOGOUT
def logout_view(request):
    logout(request)
    return redirect('task')


# REGISTER
def register(request):
    if request.method == "POST":

        username = request.POST.get("username")
        email = request.POST.get("email")
        password = request.POST.get("password")
        confirm_password = request.POST.get("confirm_password")

        if password != confirm_password:
            return render(request, "register.html", {
                "error": "Passwords do not match"
            })

        if User.objects.filter(username=username).exists():
            return render(request, "register.html", {
                "error": "Username already exists"
            })

        User.objects.create_user(
            username=username,
            email=email,
            password=password
        )

        return redirect("login")

    return render(request, "register.html")


# MAIN PAGE
@login_required
def logic(request):

    stats, _ = UserStats.objects.get_or_create(user=request.user)

    if request.method == "POST":
        Task.objects.create(
            user=request.user,
            title=request.POST.get("task"),
            date=request.POST.get("date"),
            time=request.POST.get("time")
        )

        stats.tasks_created += 1
        stats.save()

        return redirect("logic")

    tasks = Task.objects.filter(user=request.user)

    return render(request, "logic.html", {
        "tasks": tasks,
        "stats": stats
    })


# DELETE TASK
@login_required
def delete_task(request, task_id):

    task = get_object_or_404(Task, id=task_id, user=request.user)

    stats, _ = UserStats.objects.get_or_create(user=request.user)
    stats.tasks_deleted += 1
    stats.save()

    task.delete()
    return redirect("logic")


# EDIT TASK
@login_required
def edit_task(request, task_id):

    task = get_object_or_404(Task, id=task_id, user=request.user)

    if request.method == "POST":

        task.title = request.POST.get("task")
        task.date = request.POST.get("date")
        task.time = request.POST.get("time")
        task.save()

        stats, _ = UserStats.objects.get_or_create(user=request.user)
        stats.tasks_edited += 1
        stats.save()

        return redirect("logic")

    return render(request, "edit_task.html", {"task": task})
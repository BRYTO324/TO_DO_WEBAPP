from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login
from django.contrib.auth import views as auth_views
from .forms import SignUpForm, TaskForm
from .models import Task, Category, Profile
from django.utils import timezone
from django.http import HttpResponse
from django.template.loader import render_to_string
from .forms import ProfileForm
from django.contrib import messages
from datetime import timedelta
from django.contrib.auth.forms import UserChangeForm


@login_required
def profile_view(request):
    profile, _ = Profile.objects.get_or_create(user=request.user)
    if request.method == 'POST':
        form = ProfileForm(request.POST, request.FILES, instance=profile)
        if form.is_valid():
            form.save()
            messages.success(request, "Profile updated.")
            return redirect('profile')
    else:
        form = ProfileForm(instance=profile)
    return render(request, 'todo_app/profile.html', {'form': form})



def signup_view(request):
    if request.user.is_authenticated:
        return redirect('task_list')
    if request.method == 'POST':
        form = SignUpForm(request.POST)
        if form.is_valid():
            user = form.save()
            Profile.objects.get_or_create(user=user)  # ensure profile exists
            login(request, user)
            return redirect('task_list')
    else:
        form = SignUpForm()
    return render(request, 'todo_app/authentication.html', {'form': form, 'mode': 'signup'})


# List all tasks
@login_required
def task_list(request):
    tasks = Task.objects.filter(user=request.user)
    return render(request, 'todo_app/task_list.html', {'tasks': tasks})

# Add a new task
@login_required
def task_create(request):
    if request.method == 'POST':
        form = TaskForm(request.POST)
        if form.is_valid():
            task = form.save(commit=False)
            task.user = request.user
            task.save()
            return redirect('task_list')
    else:
        form = TaskForm()
    return render(request, 'todo_app/task_form.html', {'form': form})

# Edit a task
@login_required
def task_update(request, pk):
    task = get_object_or_404(Task, pk=pk, user=request.user)
    if request.method == 'POST':
        form = TaskForm(request.POST, instance=task)
        if form.is_valid():
            form.save()
            return redirect('task_list')
    else:
        form = TaskForm(instance=task)
    return render(request, 'todo_app/task_form.html', {'form': form})

# Delete a task
@login_required
def task_delete(request, pk):
    task = get_object_or_404(Task, pk=pk, user=request.user)
    if request.method == 'POST':
        task.delete()
        return redirect('task_list')
    return render(request, 'todo_app/task_confirm_delete.html', {'task': task})

@login_required
def category_list(request):
    cats = Category.objects.all().order_by('name')
    return render(request, 'todo_app/showCategories.html', {'categories': cats})

@login_required
def category_detail(request, slug):
    cat = get_object_or_404(Category, slug=slug)
    tasks = Task.objects.filter(user=request.user, category=cat).order_by('-created_at')
    return render(request, 'todo_app/home.html', {'tasks': tasks, 'active_category': cat})

@login_required
def completed_tasks(request):
    tasks = Task.objects.filter(user=request.user, completed=True).order_by('-created_at')
    return render(request, 'todo_app/completedTasks.html', {'tasks': tasks})

@login_required
def running_tasks(request):
    tasks = Task.objects.filter(user=request.user, completed=False).order_by('-created_at')
    return render(request, 'todo_app/runningTasks.html', {'tasks': tasks})

@login_required
def notifications_view(request):
    today = timezone.now().date()
    soon = today + timedelta(days=2)  # adjust window as you like
    overdue = Task.objects.filter(user=request.user, completed=False, due_date__lt=today)
    due_soon = Task.objects.filter(user=request.user, completed=False, due_date__gte=today, due_date__lte=soon)
    return render(request, 'todo_app/notifications.html', {
        'overdue': overdue,
        'due_soon': due_soon,
        'today': today,
    })


@login_required
def home(request):
    """
    Display all tasks for the logged-in user on the home page.
    """
    tasks = Task.objects.filter(user=request.user).order_by('-created_at')
    return render(request, 'todo_app/task_list.html', {'tasks': tasks})

@login_required
def edit_profile(request):
    if request.method == "POST":
        form = UserChangeForm(request.POST, instance=request.user)
        if form.is_valid():
            form.save()
            return redirect("profile")  # go back to profile page after saving
    else:
        form = UserChangeForm(instance=request.user)

    return render(request, "todo_app/editprofile.html", {"form": form})
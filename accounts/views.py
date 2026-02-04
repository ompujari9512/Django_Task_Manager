from django.shortcuts import render, redirect
from django.contrib.auth import login
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth.decorators import login_required
from .models import Profile
from django.db.models import Q

# VIEW 1: SIGNUP
def signup_view(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            login(request, form.save())
            return redirect('dashboard')
    else:
        form = UserCreationForm()
    return render(request, 'signup.html', {'form': form})

# VIEW 2: LOGIN 
def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(data=request.POST)
        if form.is_valid():
            login(request, form.get_user())
            return redirect('dashboard')
    else:
        form = AuthenticationForm()
    return render(request, 'login.html', {'form': form})

# VIEW 3: DASHBOARD
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .forms import TaskForm
from .models import Task

# Keep your signup_view and login_view as they are!

@login_required
@login_required
def dashboard_view(request):
    # 1. Handle the Form (Create Task)
    if request.method == 'POST':
        form = TaskForm(request.POST)
        if form.is_valid():
            task = form.save(commit=False)
            task.user = request.user
            task.save()
            return redirect('dashboard')
    else:
        form = TaskForm()
    
    # 2. Handle the Search Logic
    search_query = request.GET.get('q') # Get the search text from the URL
    if search_query:
        # Filter tasks by title OR description
        user_tasks = Task.objects.filter(
            Q(user=request.user) & 
            (Q(title__icontains=search_query) | Q(description__icontains=search_query))
        )
    else:
        # If no search, show all tasks
        user_tasks = Task.objects.filter(user=request.user)
    
    return render(request, 'dashboard.html', {'form': form, 'tasks': user_tasks})

# Add this import at the top
from django.shortcuts import render, redirect, get_object_or_404

@login_required
def update_task(request, pk):
    task = get_object_or_404(Task, id=pk)
    form = TaskForm(instance=task)  # Pre-fill the form with existing data

    if request.method == 'POST':
        form = TaskForm(request.POST, instance=task)
        if form.is_valid():
            form.save()
            return redirect('dashboard')

    return render(request, 'update_task.html', {'form': form})

@login_required
def delete_task(request, pk):
    task = get_object_or_404(Task, id=pk)
    if request.method == "POST":
        task.delete()
        return redirect('dashboard')
    
    return render(request, 'delete.html', {'item': task})

@login_required
def profile_view(request):
    # Get or create the profile to avoid errors if it doesn't exist
    profile, created = Profile.objects.get_or_create(user=request.user)
    
    if request.method == 'POST':
        # Check if they uploaded an image
        if 'image' in request.FILES:
            profile.image = request.FILES['image']
            profile.save()
            return redirect('profile')
            
    return render(request, 'profile.html', {'profile': profile})
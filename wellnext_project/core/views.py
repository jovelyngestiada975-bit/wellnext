from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout
from django.contrib.auth.models import User
from .models import Profile, Post, Comment
from django.contrib.auth.decorators import login_required
import random
import string

def generate_id():
    return 'WN-' + ''.join(random.choices(string.ascii_uppercase + string.digits, k=8))

# --- NEW FEATURE: Dark Mode Toggle (Server Side) ---
def toggle_dark_mode(request):
    # Get current state (default is False/Off)
    current_mode = request.session.get('dark_mode', False)
    # Flip the switch (True -> False, or False -> True)
    request.session['dark_mode'] = not current_mode
    # Reload the page the user was just on
    return redirect(request.META.get('HTTP_REFERER', 'home'))

def register_view(request):
    if request.user.is_authenticated:
        return redirect('home')
    if request.method == 'POST':
        username = request.POST.get('username')
        if User.objects.filter(username=username).exists():
            return render(request, 'form.html', {'error': 'Username already taken'})
        
        user = User.objects.create_user(username=username, password='temp_password')
        wn_id = generate_id()
        Profile.objects.create(user=user, wellnext_id=wn_id)
        
        login(request, user)
        request.session['new_id'] = wn_id 
        return redirect('home')
    return render(request, 'form.html')

def login_by_id_view(request):
    if request.method == 'POST':
        wn_id = request.POST.get('loginID')
        try:
            profile = Profile.objects.get(wellnext_id=wn_id)
            login(request, profile.user)
            return redirect('home')
        except Profile.DoesNotExist:
            return render(request, 'already.html', {'error': 'Invalid ID'})
    return render(request, 'already.html')

@login_required(login_url='register')
def home_view(request):
    if request.method == 'POST':
        if 'post_text' in request.POST:
            Post.objects.create(author=request.user, text=request.POST['post_text'])
        elif 'mood' in request.POST:
            mood = request.POST['mood']
            Post.objects.create(author=request.user, text=f"Checked in feeling: {mood}", is_system=True)
        elif 'comment_text' in request.POST:
            post_id = request.POST['post_id']
            post = Post.objects.get(id=post_id)
            Comment.objects.create(post=post, author=request.user, text=request.POST['comment_text'])
        return redirect('home')

    posts = Post.objects.all()
    new_id = request.session.pop('new_id', None)
    return render(request, 'index.html', {'posts': posts, 'new_id': new_id})

@login_required
def profile_view(request):
    if request.method == 'POST':
        new_name = request.POST.get('new_username')
        if new_name and not User.objects.filter(username=new_name).exists():
            request.user.username = new_name
            request.user.save()
            return redirect('profile')
    return render(request, 'profile.html')

@login_required
def view_user_profile(request, user_id):
    view_user = get_object_or_404(User, id=user_id)
    return render(request, 'view-Profile.html', {'profile_user': view_user})

def logout_view(request):
    logout(request)
    return redirect('register')
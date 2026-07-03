from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from .models import Post, Profile, Like, Comment

# 1. Home Feed View
def home(request):
    if request.method == 'POST':
        if not request.user.is_authenticated:
            messages.info(request, "Please login first!")
            return redirect('login')
            
        # Handling Post Creation
        if 'caption' in request.POST:
            caption = request.POST.get('caption')
            image = request.FILES.get('image')
            if caption:
                Post.objects.create(user=request.user, caption=caption, image=image)
                return redirect('home')
                
        # Handling Comment submission (Fixed Request Session)
        elif 'comment_content' in request.POST:
            post_id = request.POST.get('post_id')
            content = request.POST.get('comment_content')
            post_obj = get_object_or_404(Post, id=post_id)
            if content:
                Comment.objects.create(user=request.user, post=post_obj, content=content)
                return redirect('home')
        
    posts = Post.objects.all().order_by('-created_at')
    return render(request, 'social/home.html', {'posts': posts})

# 2. Like/Unlike View
@login_required
def like_post(request, post_id):
    post_obj = get_object_or_404(Post, id=post_id)
    like_filter = Like.objects.filter(user=request.user, post=post_obj)
    
    if like_filter.exists():
        like_filter.delete()
    else:
        Like.objects.create(user=request.user, post=post_obj)
        
    return redirect('home')

# 3. Delete Post View
@login_required
def delete_post(request, post_id):
    post_obj = get_object_or_404(Post, id=post_id)
    if post_obj.user == request.user:
        post_obj.delete()
        messages.success(request, "Post deleted successfully!")
    else:
        messages.error(request, "You are not authorized to delete this post!")
    return redirect('home')

# 4. Register View (Fixed Old Session conflict)
def register_view(request):
    if request.method == 'POST':
        user_name = request.POST.get('username')
        pass_word = request.POST.get('password')
        
        if User.objects.filter(username=user_name).exists():
            messages.error(request, "Username already taken!")
            return redirect('register')
            
        # Naya user banane se pehle agar koi logged in hai toh logout karo
        if request.user.is_authenticated:
            logout(request)
            
        user = User.objects.create_user(username=user_name, password=pass_word)
        login(request, user)
        return redirect('home')
        
    return render(request, 'social/register.html')

# 5. Login View
def login_view(request):
    if request.method == 'POST':
        user_name = request.POST.get('username')
        pass_word = request.POST.get('password')
        user = authenticate(request, username=user_name, password=pass_word)
        if user is not None:
            login(request, user)
            return redirect('home')
        else:
            messages.error(request, "Invalid username or password!")
            return redirect('login')
    return render(request, 'social/login.html')

# 6. Logout View
def logout_view(request):
    logout(request)
    return redirect('home')

# 7. Profile View
@login_required
def profile_view(request):
    if request.method == 'POST':
        if request.FILES.get('dp'):
            profile = request.user.profile
            profile.image = request.FILES.get('dp')
            profile.save()
            return redirect('profile')
    return render(request, 'social/profile.html')
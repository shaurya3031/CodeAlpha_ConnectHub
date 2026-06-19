from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from .models import Profile, Post, Comment, Like, Follow
from django.db.models import Exists, OuterRef

@login_required
def home(request):
    # Fetch user IDs that the current user is following
    following_ids = Follow.objects.filter(follower=request.user).values_list('user_id', flat=True)
    
    # Annotate posts to see if the current user liked them
    user_liked = Like.objects.filter(user=request.user, post=OuterRef('pk'))
    posts = Post.objects.annotate(
        liked_by_user=Exists(user_liked)
    ).order_by('-created_at')
    
    # Suggest accounts to follow (exclude self and already followed users)
    suggestions = User.objects.exclude(id=request.user.id).exclude(id__in=following_ids)[:5]
    
    return render(request, 'home.html', {
        'posts': posts,
        'suggestions': suggestions,
        'following_ids': list(following_ids)
    })

@login_required
def create_post(request):
    if request.method == "POST":
        content = request.POST.get('content', '').strip()
        image = request.FILES.get('image')
        if content or image:
            Post.objects.create(
                user=request.user,
                content=content,
                image=image
            )
        return redirect('/')
    return render(request, 'create_post.html')

def signup_view(request):
    if request.user.is_authenticated:
        return redirect('/')
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('/')
    else:
        form = UserCreationForm()
    return render(request, 'signup.html', {'form': form})

def login_view(request):
    if request.user.is_authenticated:
        return redirect('/')
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            next_url = request.GET.get('next', '/')
            return redirect(next_url)
    else:
        form = AuthenticationForm()
    return render(request, 'login.html', {'form': form})

def logout_view(request):
    logout(request)
    return redirect('login')

@login_required
def profile_view(request, username):
    profile_user = get_object_or_404(User, username=username)
    profile, created = Profile.objects.get_or_create(user=profile_user)
    
    posts = Post.objects.filter(user=profile_user).annotate(
        liked_by_user=Exists(Like.objects.filter(user=request.user, post=OuterRef('pk')))
    ).order_by('-created_at')
    
    is_following = Follow.objects.filter(follower=request.user, user=profile_user).exists()
    followers_count = Follow.objects.filter(user=profile_user).count()
    following_count = Follow.objects.filter(follower=profile_user).count()
    
    return render(request, 'profile.html', {
        'profile_user': profile_user,
        'profile': profile,
        'posts': posts,
        'is_following': is_following,
        'followers_count': followers_count,
        'following_count': following_count,
    })

@login_required
def edit_profile(request):
    if request.method == 'POST':
        bio = request.POST.get('bio', '').strip()
        profile, created = Profile.objects.get_or_create(user=request.user)
        profile.bio = bio
        profile.save()
    return redirect(f'/profile/{request.user.username}/')

@login_required
def toggle_like(request, post_id):
    post = get_object_or_404(Post, id=post_id)
    like_obj = Like.objects.filter(user=request.user, post=post)
    if like_obj.exists():
        like_obj.delete()
    else:
        Like.objects.create(user=request.user, post=post)
    
    referer = request.META.get('HTTP_REFERER', '/')
    return redirect(referer)

@login_required
def add_comment(request, post_id):
    if request.method == 'POST':
        post = get_object_or_404(Post, id=post_id)
        text = request.POST.get('text', '').strip()
        if text:
            Comment.objects.create(user=request.user, post=post, text=text)
    
    referer = request.META.get('HTTP_REFERER', '/')
    return redirect(referer)

@login_required
def toggle_follow(request, username):
    target_user = get_object_or_404(User, username=username)
    if target_user != request.user:
        follow_obj = Follow.objects.filter(follower=request.user, user=target_user)
        if follow_obj.exists():
            follow_obj.delete()
        else:
            Follow.objects.create(follower=request.user, user=target_user)
            
    referer = request.META.get('HTTP_REFERER', f'/profile/{username}/')
    return redirect(referer)

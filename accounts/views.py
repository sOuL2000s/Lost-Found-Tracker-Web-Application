# accounts/views.py

from django.shortcuts import render, redirect
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.forms import AuthenticationForm
from django.contrib import messages
from django.contrib.auth.decorators import login_required, user_passes_test
from .forms import UserRegisterForm
from items.models import LostFoundItem
from items.forms import LostFoundItemForm # We'll create this form next

def register_request(request):
    if request.method == "POST":
        form = UserRegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, "Registration successful!")
            return redirect("accounts:dashboard")
        messages.error(request, "Registration failed. Invalid information.")
    else:
        form = UserRegisterForm()
    return render(request, "accounts/register.html", {"form": form})

def login_request(request):
    if request.method == "POST":
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(username=username, password=password)
            if user is not None:
                login(request, user)
                messages.info(request, f"You are now logged in as {username}.")
                return redirect("accounts:dashboard") # Redirect to dashboard after login
            else:
                messages.error(request, "Invalid username or password.")
        else:
            messages.error(request, "Invalid username or password.")
    else:
        form = AuthenticationForm()
    return render(request, "accounts/login.html", {"form": form})

@login_required
def logout_request(request):
    logout(request)
    messages.info(request, "You have successfully logged out.")
    return redirect("core:home") # Redirect to home after logout

@login_required
def dashboard_view(request):
    user_items = LostFoundItem.objects.filter(contact_email=request.user.email).order_by('-timestamp')
    context = {
        'user_items': user_items
    }
    return render(request, 'accounts/dashboard.html', context)

@login_required
@user_passes_test(lambda u: u.is_staff or u.is_superuser) # Only staff/superusers can access
def admin_dashboard_view(request):
    # This is your custom admin dashboard.
    # You can add statistics, quick links, etc. here.
    total_items = LostFoundItem.objects.count()
    lost_items = LostFoundItem.objects.filter(item_type='lost').count()
    found_items = LostFoundItem.objects.filter(item_type='found').count()
    resolved_items = LostFoundItem.objects.filter(is_resolved=True).count()

    context = {
        'total_items': total_items,
        'lost_items': lost_items,
        'found_items': found_items,
        'resolved_items': resolved_items,
    }
    return render(request, 'accounts/admin_dashboard.html', context)

@login_required
def post_item_view(request):
    if request.method == 'POST':
        form = LostFoundItemForm(request.POST, request.FILES)
        if form.is_valid():
            item = form.save(commit=False)
            # Automatically fill contact info from logged-in user if available
            item.contact_email = request.user.email
            if request.user.first_name and request.user.last_name:
                item.contact_description = f"{request.user.first_name} {request.user.last_name} ({request.user.email})"
            else:
                item.contact_description = request.user.email

            item.save()
            messages.success(request, "Your item has been posted successfully!")
            return redirect('items:item_detail', pk=item.pk) # Redirect to the new item's detail page
        else:
            messages.error(request, "There was an error with your submission.")
    else:
        form = LostFoundItemForm()
    return render(request, 'accounts/post_item.html', {'form': form})
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from accounts.forms import CustomerCreationForm, SellerCreationForm
from accounts.models import Customer, Seller


def redirect_if_authenticated(request, redirect_url="dashboard"):
    """Utility to prevent authenticated users from accessing signup/login pages."""
    if request.user.is_authenticated:
        return redirect(redirect_url)
    return None


def signup_choice_view(request):
    """Presents the user with a choice to sign up as a customer or a seller."""
    if (resp := redirect_if_authenticated(request)):
        return resp
    return render(request, "accounts/singup_choice.html")


def handle_signup(request, form_class, create_profile, template_name):
    if (resp := redirect_if_authenticated(request)):
        return resp

    if request.method == "POST":
        form = form_class(request.POST)
        if form.is_valid():
            user = form.save()
            create_profile(user, form)
            login(request, user)
            return redirect("dashboard")
    else:
        form = form_class()

    return render(request, template_name, {"form": form})


def customer_signup_view(request):
    return handle_signup(
        request,
        CustomerCreationForm,
        lambda user, form: Customer.objects.create(user=user),
        "accounts/customer_signup.html",  
    )


def seller_signup_view(request):
    return handle_signup(
        request,
        SellerCreationForm,
        lambda user, form: Seller.objects.create(
            user=user, business_name=form.cleaned_data.get("business_name")
        ),
        "accounts/seller_signup.html",    
    )


def login_view(request):
    """Handles user login."""
    if (resp := redirect_if_authenticated(request)):
        return resp

    error_message = None

    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request=request, username=username, password=password)

        if user:
            login(request, user)
            return redirect("dashboard")
        error_message = "Invalid username or password."

    return render(request, "accounts/login.html", {"error": error_message})


@login_required(login_url="/")
def dashboard_view(request):
    """User dashboard view with role check."""
    is_seller = hasattr(request.user, "seller_profile")
    return render(request, "accounts/dashboard.html", {"is_seller": is_seller})


def logout_view(request):
    """Logs out the user."""
    logout(request)
    return redirect("login")

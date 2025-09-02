from django.urls import path
from . import views

urlpatterns = [
    # Authentication
    path("", views.login_view, name="home"),   # default route → login
    path("login/", views.login_view, name="login"),
    path("logout/", views.logout_view, name="logout"),

    # Signup
    path("signup/", views.signup_choice_view, name="signup_choice"),
    path("signup/customer/", views.customer_signup_view, name="customer_signup"),
    path("signup/seller/", views.seller_signup_view, name="seller_signup"),

    # Dashboard
    path("dashboard/", views.dashboard_view, name="dashboard"),
]

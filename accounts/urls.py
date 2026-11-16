from django.urls import path, reverse_lazy
from django.contrib.auth import views as auth_views
from django.contrib.auth.views import LogoutView
from . import views
from .forms import StyledPasswordResetForm, StyledSetPasswordForm

app_name = "accounts"

urlpatterns = [
    path('login/', auth_views.LoginView.as_view(template_name="accounts/login.html"), name="login"),
    path('register/', views.register_view, name="register"),
    path('logout/', auth_views.LogoutView.as_view(next_page="core:homepage"), name="logout"),
    path('profile/', views.profile_view, name="profile"),

    # password reset urls
    path("password_reset/",
            auth_views.PasswordResetView.as_view(
                form_class=StyledPasswordResetForm,
                success_url=reverse_lazy("accounts:password_reset_done"),
            ),
            name="password_reset"
        ),
    path("password_reset/done/",
        auth_views.PasswordResetDoneView.as_view(),
         name="password_reset_done"
        ),
    path("reset/<uidb64>/<token>/",
            auth_views.PasswordResetConfirmView.as_view(
                form_class=StyledSetPasswordForm,
                success_url=reverse_lazy("accounts:password_reset_complete"),
            ),
            name="password_reset_confirm"
        ),
    path("reset/done/",
            auth_views.PasswordResetCompleteView.as_view(),
            name="password_reset_complete"
        ),
]

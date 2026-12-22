from django.urls import path
from django.views.generic import RedirectView

from .views import SignUpView

urlpatterns = [
    path("signup/", SignUpView.as_view(), name="signup"),
    # LOGIN_REDIRECT_URL по умолчанию указывает на /accounts/profile/, которого нет.
    # Пока настройка не задана, отправляем покупателя на витрину.
    path(
        "profile/",
        RedirectView.as_view(pattern_name="catalog:product_list", permanent=False),
    ),
]

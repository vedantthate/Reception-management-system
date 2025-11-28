from django.urls import path
from .views import Login ,LogoutView

urlpatterns = [
    path('', Login, name='login'),
    path('logout/', LogoutView, name='logout')
]

from django.urls import path

from .views import ProductView

urlpatterns = [
    path('aaa', ProductView.as_view(), name='product'),

]
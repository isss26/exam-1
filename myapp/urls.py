from django.urls import path
from .views import home, create_category, update_category, delete_category, create_ticket, uptade_ticket, delete_ticker

urlpatterns = [
    path('', home, name='home'),
    path('create_category/', create_category, name='create_category'),
    path('update_category/<int:pk>/', update_category, name='update_category'),
    path('delete_category/<int:pk>/', delete_category, name='delete_category'),
    path('create_ticket/', create_ticket, name='create_ticket'),
    path('uptade_ticket/<int:pk>/', uptade_ticket, name='uptade_ticket'),
    path('delete_ticker/<int:pk>/', delete_ticker, name='delete_ticker')
    
    
]
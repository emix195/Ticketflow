from django.urls import path
from .views import create_ticket, ticket_list, ticket_detail

urlpatterns = [
    path('', create_ticket, name='create_ticket'),
    path('tickets/', ticket_list, name='ticket_list'),
    path('tickets/<int:ticket_id>/', ticket_detail, name='ticket_detail'),
]
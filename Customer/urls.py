from django.urls import path
from .views import *

urlpatterns = [
    path('all/customers/',CustomerListView.as_view()),
    path('add/customers/',CustomerAddView.as_view()),
    path('Update/customer/<int:id>/',CustomerUpdateView.as_view(),name='customer_update'),
    path('Delete/customer/<int:id>/',CustomerDeleteView.as_view(),name='customer_delete'),
]
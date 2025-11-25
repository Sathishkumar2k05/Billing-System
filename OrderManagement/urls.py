from django.urls import path
from .views import *

urlpatterns = [
    path('add/orders/',OrdersAddView.as_view()),
    path('orders/',OrdersListView.as_view()),
    path('delete/order/<int:id>/',OrdersDeleteView.as_view(),name='order_delete'),
    path('update/order/<int:id>/',OrdersUpdateView.as_view(),name='order_update'),
]

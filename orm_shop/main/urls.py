from django.urls import path
from .views import cars_list_view, car_details_view, sales_by_car

urlpatterns = [
    path('', cars_list_view, name='list'),
    path('<int:car_id>/', car_details_view, name='details'),
    path('<int:car_id>/sales/', sales_by_car, name='sales')
]
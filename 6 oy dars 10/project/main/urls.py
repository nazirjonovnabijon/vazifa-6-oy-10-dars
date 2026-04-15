from django.urls import path 

from.views import *

urlpatterns = [
    path("" , home , name="home"),
    path("detail/<int:car_id>/" , detail , name='detail'),
    path("brand/<int:brand_id>/" , car_by_brand , name="car_by_brand") , 
    path('add/car/' , add_car , name="add_car") , 
    path("add/brand/" , add_brand , name="add_brand") , 
    path('update/<int:pk>/car/' , update_car , name='update_car'),
    path('update/<int:pk>/brand/' , update_brand , name='update_brand'),
    path('delete/<int:pk>/car/' , delete_car , name='delete_car') ,
    path('delete/<int:pk>/brand/' , delete_brand , name='delete_brand')
]
    
from django.urls import path

from . import views

app_name = 'demo'

urlpatterns = [
    path('orders/', views.orders, name='orders'),
    path('order/<int:id>', views.single_order, name='single_order'),
    path('products/category/<str:category>/status/<str:status>/', views.products, name='products'),
    
    path('form-demo/', views.form_demo, name='form_demo'),
    path('form-demo-cbv/', views.FormView.as_view(), name='form-view-cbv'),
    path('products-cbv/<int:id>', views.ProductView.as_view(), name='product-view-cbv'),
    
    path('tasks/', views.TaskView.as_view(), name='all_tasks')
]



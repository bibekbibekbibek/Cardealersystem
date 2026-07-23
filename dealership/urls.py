from django.urls import path
from django.contrib.auth.decorators import login_required
from . import views

urlpatterns = [
    # Auth
    path('login/', views.CustomLoginView.as_view(), name='login'),
    path('logout/', views.logout_view, name='logout'),

    # Dashboard
    path('', login_required(views.DashboardView.as_view()), name='dashboard'),

    # Cars
    path('cars/', login_required(views.CarListView.as_view()), name='car_list'),
    path('cars/add/', login_required(views.CarCreateView.as_view()), name='car_create'),
    path('cars/<int:pk>/', login_required(views.CarDetailView.as_view()), name='car_detail'),
    path('cars/<int:pk>/edit/', login_required(views.CarUpdateView.as_view()), name='car_update'),
    path('cars/<int:pk>/delete/', login_required(views.CarDeleteView.as_view()), name='car_delete'),

    # Customers
    path('customers/', login_required(views.CustomerListView.as_view()), name='customer_list'),
    path('customers/add/', login_required(views.CustomerCreateView.as_view()), name='customer_create'),
    path('customers/<int:pk>/', login_required(views.CustomerDetailView.as_view()), name='customer_detail'),
    path('customers/<int:pk>/edit/', login_required(views.CustomerUpdateView.as_view()), name='customer_update'),
    path('customers/<int:pk>/delete/', login_required(views.CustomerDeleteView.as_view()), name='customer_delete'),

    # Staff
    path('staff/', login_required(views.StaffListView.as_view()), name='staff_list'),
    path('staff/add/', login_required(views.StaffCreateView.as_view()), name='staff_create'),
    path('staff/<int:pk>/', login_required(views.StaffDetailView.as_view()), name='staff_detail'),
    path('staff/<int:pk>/edit/', login_required(views.StaffUpdateView.as_view()), name='staff_update'),
    path('staff/<int:pk>/delete/', login_required(views.StaffDeleteView.as_view()), name='staff_delete'),

    # Sales
    path('sales/', login_required(views.SaleListView.as_view()), name='sale_list'),
    path('sales/add/', login_required(views.SaleCreateView.as_view()), name='sale_create'),
    path('sales/<int:pk>/', login_required(views.SaleDetailView.as_view()), name='sale_detail'),
    path('sales/<int:pk>/edit/', login_required(views.SaleUpdateView.as_view()), name='sale_update'),
    path('sales/<int:pk>/delete/', login_required(views.SaleDeleteView.as_view()), name='sale_delete'),

    # Services
    path('services/', login_required(views.ServiceListView.as_view()), name='service_list'),
    path('services/add/', login_required(views.ServiceCreateView.as_view()), name='service_create'),
    path('services/<int:pk>/', login_required(views.ServiceDetailView.as_view()), name='service_detail'),
    path('services/<int:pk>/edit/', login_required(views.ServiceUpdateView.as_view()), name='service_update'),
    path('services/<int:pk>/delete/', login_required(views.ServiceDeleteView.as_view()), name='service_delete'),

    # Reports
    path('reports/', login_required(views.ReportsView.as_view()), name='reports'),
]

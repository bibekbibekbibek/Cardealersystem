from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout
from django.contrib.auth.views import LoginView
from django.contrib import messages
from django.views.generic import (
    TemplateView, ListView, DetailView, CreateView, UpdateView, DeleteView, View,
)
from django.urls import reverse_lazy
from django.db.models import Sum, Count, Q
from django.db.models.functions import TruncMonth
from django.utils import timezone
from datetime import timedelta
import json

from .models import Car, Customer, Staff, Sale, Service
from .forms import (
    CarForm, CustomerForm, StaffForm, SaleForm, ServiceForm, LoginForm,
    ReportDateFilterForm, ReportStaffFilterForm, ReportCustomerFilterForm,
)
from .mixins import SearchMixin, ManagerRequiredMixin, AdminRequiredMixin, DeleteMessageMixin
from .auth_setup import ensure_default_users


# ─── Authentication ───────────────────────────────────────────────────────────

class CustomLoginView(LoginView):
    template_name = 'registration/login.html'
    authentication_form = LoginForm
    redirect_authenticated_user = True

    def dispatch(self, request, *args, **kwargs):
        ensure_default_users()
        return super().dispatch(request, *args, **kwargs)


def logout_view(request):
    logout(request)
    messages.info(request, 'You have been logged out successfully.')
    return redirect('login')


# ─── Dashboard ────────────────────────────────────────────────────────────────

class DashboardView(TemplateView):
    template_name = 'dealership/dashboard.html'

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['total_cars'] = Car.objects.count()
        ctx['available_cars'] = Car.objects.filter(status='Available').count()
        ctx['sold_cars'] = Car.objects.filter(status='Sold').count()
        ctx['total_customers'] = Customer.objects.count()
        ctx['total_staff'] = Staff.objects.count()
        ctx['total_revenue'] = Sale.objects.aggregate(total=Sum('sale_price'))['total'] or 0
        ctx['recent_sales'] = Sale.objects.select_related(
            'car', 'customer', 'staff'
        )[:5]
        ctx['recent_services'] = Service.objects.select_related(
            'car', 'staff'
        )[:5]

        # Chart data: monthly sales
        monthly = (
            Sale.objects
            .annotate(month=TruncMonth('sale_date'))
            .values('month')
            .annotate(total=Sum('sale_price'), count=Count('id'))
            .order_by('month')[:12]
        )
        ctx['chart_months'] = json.dumps([
            m['month'].strftime('%b %Y') if m['month'] else '' for m in monthly
        ])
        ctx['chart_revenue'] = json.dumps([float(m['total']) for m in monthly])

        # Chart data: car status
        ctx['chart_status_labels'] = json.dumps(['Available', 'Sold'])
        ctx['chart_status_data'] = json.dumps([
            ctx['available_cars'], ctx['sold_cars']
        ])

        return ctx


# ─── Cars ─────────────────────────────────────────────────────────────────────

class CarListView(SearchMixin, ListView):
    model = Car
    template_name = 'dealership/cars/list.html'
    context_object_name = 'cars'
    paginate_by = 10
    search_fields = ['make', 'model', 'colour', 'fuel_type', 'transmission']

    def get_queryset(self):
        qs = super().get_queryset()
        status = self.request.GET.get('status')
        if status in ('Available', 'Sold'):
            qs = qs.filter(status=status)
        return self.apply_search(qs)

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['status_filter'] = self.request.GET.get('status', '')
        ctx['form'] = CarForm()
        return ctx


class CarDetailView(DetailView):
    model = Car
    template_name = 'dealership/cars/detail.html'
    context_object_name = 'car'

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['sales'] = list(
            Sale.objects.filter(car=self.object).select_related('customer', 'staff')
        )
        ctx['services'] = self.object.services.select_related('staff')
        return ctx


class CarCreateView(CreateView):
    model = Car
    form_class = CarForm
    template_name = 'dealership/cars/form.html'
    success_url = reverse_lazy('car_list')

    def form_valid(self, form):
        messages.success(self.request, f'Car "{form.instance}" added successfully.')
        return super().form_valid(form)


class CarUpdateView(UpdateView):
    model = Car
    form_class = CarForm
    template_name = 'dealership/cars/form.html'
    success_url = reverse_lazy('car_list')

    def form_valid(self, form):
        messages.success(self.request, f'Car "{form.instance}" updated successfully.')
        return super().form_valid(form)


class CarDeleteView(ManagerRequiredMixin, DeleteMessageMixin, DeleteView):
    model = Car
    template_name = 'dealership/cars/confirm_delete.html'
    success_url = reverse_lazy('car_list')


# ─── Customers ────────────────────────────────────────────────────────────────

class CustomerListView(SearchMixin, ListView):
    model = Customer
    template_name = 'dealership/customers/list.html'
    context_object_name = 'customers'
    paginate_by = 10
    search_fields = ['first_name', 'last_name', 'email', 'phone', 'city', 'postcode']

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['form'] = CustomerForm()
        return ctx


class CustomerDetailView(DetailView):
    model = Customer
    template_name = 'dealership/customers/detail.html'
    context_object_name = 'customer'

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['purchases'] = self.object.purchases.select_related('car', 'staff')
        return ctx


class CustomerCreateView(CreateView):
    model = Customer
    form_class = CustomerForm
    template_name = 'dealership/customers/form.html'
    success_url = reverse_lazy('customer_list')

    def form_valid(self, form):
        messages.success(self.request, f'Customer "{form.instance}" added successfully.')
        return super().form_valid(form)


class CustomerUpdateView(UpdateView):
    model = Customer
    form_class = CustomerForm
    template_name = 'dealership/customers/form.html'
    success_url = reverse_lazy('customer_list')

    def form_valid(self, form):
        messages.success(self.request, f'Customer "{form.instance}" updated successfully.')
        return super().form_valid(form)


class CustomerDeleteView(ManagerRequiredMixin, DeleteMessageMixin, DeleteView):
    model = Customer
    template_name = 'dealership/customers/confirm_delete.html'
    success_url = reverse_lazy('customer_list')


# ─── Staff ────────────────────────────────────────────────────────────────────

class StaffListView(SearchMixin, ListView):
    model = Staff
    template_name = 'dealership/staff/list.html'
    context_object_name = 'staff_members'
    paginate_by = 10
    search_fields = ['first_name', 'last_name', 'job_title', 'email', 'phone']

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['form'] = StaffForm()
        return ctx


class StaffDetailView(DetailView):
    model = Staff
    template_name = 'dealership/staff/detail.html'
    context_object_name = 'staff_member'

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['sales'] = self.object.sales.select_related('car', 'customer')
        ctx['services'] = self.object.services.select_related('car')
        return ctx


class StaffCreateView(AdminRequiredMixin, CreateView):
    model = Staff
    form_class = StaffForm
    template_name = 'dealership/staff/form.html'
    success_url = reverse_lazy('staff_list')

    def form_valid(self, form):
        messages.success(self.request, f'Staff member "{form.instance}" added successfully.')
        return super().form_valid(form)


class StaffUpdateView(AdminRequiredMixin, UpdateView):
    model = Staff
    form_class = StaffForm
    template_name = 'dealership/staff/form.html'
    success_url = reverse_lazy('staff_list')

    def form_valid(self, form):
        messages.success(self.request, f'Staff member "{form.instance}" updated successfully.')
        return super().form_valid(form)


class StaffDeleteView(AdminRequiredMixin, DeleteMessageMixin, DeleteView):
    model = Staff
    template_name = 'dealership/staff/confirm_delete.html'
    success_url = reverse_lazy('staff_list')


# ─── Sales ────────────────────────────────────────────────────────────────────

class SaleListView(SearchMixin, ListView):
    model = Sale
    template_name = 'dealership/sales/list.html'
    context_object_name = 'sales'
    paginate_by = 10
    search_fields = [
        'car__make', 'car__model', 'customer__first_name',
        'customer__last_name', 'staff__first_name', 'staff__last_name',
        'payment_method',
    ]

    def get_queryset(self):
        return self.apply_search(
            Sale.objects.select_related('car', 'customer', 'staff')
        )

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['form'] = SaleForm()
        return ctx


class SaleDetailView(DetailView):
    model = Sale
    template_name = 'dealership/sales/detail.html'
    context_object_name = 'sale'


class SaleCreateView(CreateView):
    model = Sale
    form_class = SaleForm
    template_name = 'dealership/sales/form.html'
    success_url = reverse_lazy('sale_list')

    def form_valid(self, form):
        messages.success(self.request, 'Sale recorded successfully. Car status updated to Sold.')
        return super().form_valid(form)


class SaleUpdateView(ManagerRequiredMixin, UpdateView):
    model = Sale
    form_class = SaleForm
    template_name = 'dealership/sales/form.html'
    success_url = reverse_lazy('sale_list')

    def form_valid(self, form):
        messages.success(self.request, 'Sale updated successfully.')
        return super().form_valid(form)


class SaleDeleteView(ManagerRequiredMixin, DeleteMessageMixin, DeleteView):
    model = Sale
    template_name = 'dealership/sales/confirm_delete.html'
    success_url = reverse_lazy('sale_list')

    def before_delete(self):
        self._car = self.object.car

    def delete(self, request, *args, **kwargs):
        response = super().delete(request, *args, **kwargs)
        if response.status_code == 302 and hasattr(self, '_car'):
            if not Sale.objects.filter(car=self._car).exists():
                Car.objects.filter(pk=self._car.pk).update(status='Available')
        return response


# ─── Services ─────────────────────────────────────────────────────────────────

class ServiceListView(SearchMixin, ListView):
    model = Service
    template_name = 'dealership/services/list.html'
    context_object_name = 'services'
    paginate_by = 10
    search_fields = [
        'car__make', 'car__model', 'staff__first_name',
        'staff__last_name', 'service_type', 'notes',
    ]

    def get_queryset(self):
        return self.apply_search(
            Service.objects.select_related('car', 'staff')
        )

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['form'] = ServiceForm()
        return ctx


class ServiceDetailView(DetailView):
    model = Service
    template_name = 'dealership/services/detail.html'
    context_object_name = 'service'


class ServiceCreateView(CreateView):
    model = Service
    form_class = ServiceForm
    template_name = 'dealership/services/form.html'
    success_url = reverse_lazy('service_list')

    def form_valid(self, form):
        messages.success(self.request, 'Service record added successfully.')
        return super().form_valid(form)


class ServiceUpdateView(UpdateView):
    model = Service
    form_class = ServiceForm
    template_name = 'dealership/services/form.html'
    success_url = reverse_lazy('service_list')

    def form_valid(self, form):
        messages.success(self.request, 'Service record updated successfully.')
        return super().form_valid(form)


class ServiceDeleteView(ManagerRequiredMixin, DeleteMessageMixin, DeleteView):
    model = Service
    template_name = 'dealership/services/confirm_delete.html'
    success_url = reverse_lazy('service_list')


# ─── Reports ──────────────────────────────────────────────────────────────────

class ReportsView(TemplateView):
    template_name = 'dealership/reports/index.html'

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        today = timezone.now().date()

        # Report 1: Cars Available for Sale
        ctx['available_cars'] = Car.objects.filter(status='Available')

        # Report 2: Sales by Date
        date_form = ReportDateFilterForm(self.request.GET)
        ctx['date_form'] = date_form
        sales_by_date = Sale.objects.select_related('car', 'customer', 'staff')
        if date_form.is_valid():
            if date_form.cleaned_data.get('sale_date'):
                selected_date = date_form.cleaned_data['sale_date']
                sales_by_date = sales_by_date.filter(sale_date=selected_date)
                ctx['selected_date'] = selected_date
        else:
            ctx['date_form_errors'] = date_form.errors
        ctx['sales_by_date'] = sales_by_date[:50]

        # Report 3: Sales by Staff Member
        staff_form = ReportStaffFilterForm(self.request.GET)
        ctx['staff_form'] = staff_form
        sales_by_staff = Sale.objects.select_related('car', 'customer', 'staff')
        if staff_form.is_valid():
            if staff_form.cleaned_data.get('staff'):
                selected_staff = staff_form.cleaned_data['staff']
                sales_by_staff = sales_by_staff.filter(staff=selected_staff)
                ctx['selected_staff'] = selected_staff
        else:
            ctx['staff_form_errors'] = staff_form.errors
        ctx['sales_by_staff'] = sales_by_staff[:50]

        # Report 4: Total Sales Revenue
        ctx['total_revenue'] = Sale.objects.aggregate(
            total=Sum('sale_price')
        )['total'] or 0

        # Report 5: Customer Purchase History
        customer_form = ReportCustomerFilterForm(self.request.GET)
        ctx['customer_form'] = customer_form
        if customer_form.is_valid():
            if customer_form.cleaned_data.get('customer'):
                selected_customer = customer_form.cleaned_data['customer']
                ctx['selected_customer'] = selected_customer
                ctx['customer_purchases'] = Sale.objects.filter(
                    customer=selected_customer
                ).select_related('car', 'staff')
        else:
            ctx['customer_form_errors'] = customer_form.errors

        # Report 6: Cars with Service History
        ctx['serviced_cars'] = Car.objects.filter(
            services__isnull=False
        ).distinct().prefetch_related('services')

        # Report 7: Upcoming Services (next 30 days)
        ctx['upcoming_services'] = Service.objects.filter(
            service_date__gte=today,
            service_date__lte=today + timedelta(days=30),
        ).select_related('car', 'staff').order_by('service_date')

        # Report 8: Top Selling Staff
        ctx['top_staff'] = (
            Staff.objects
            .annotate(sales_count=Count('sales'), revenue=Sum('sales__sale_price'))
            .filter(sales_count__gt=0)
            .order_by('-sales_count')[:10]
        )

        # Report 9: Most Expensive Cars Sold
        ctx['expensive_sales'] = Sale.objects.select_related(
            'car', 'customer', 'staff'
        ).order_by('-sale_price')[:10]

        # Report 10: Monthly Sales Summary
        ctx['monthly_summary'] = (
            Sale.objects
            .annotate(month=TruncMonth('sale_date'))
            .values('month')
            .annotate(
                total_sales=Count('id'),
                total_revenue=Sum('sale_price'),
            )
            .order_by('-month')[:12]
        )

        return ctx

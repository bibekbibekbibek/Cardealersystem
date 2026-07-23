from django import forms
from django.contrib.auth.forms import AuthenticationForm
from django.core.exceptions import ValidationError
from django.db import models
from django.utils import timezone

from .models import Car, Customer, Staff, Sale, Service
from .validators import validate_uk_phone, validate_uk_postcode


class StyledModelForm(forms.ModelForm):
    """Base form with Bootstrap 5 styling."""

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field_name, field in self.fields.items():
            widget = field.widget
            if isinstance(widget, forms.CheckboxInput):
                widget.attrs['class'] = 'form-check-input'
            elif isinstance(widget, forms.Select):
                widget.attrs['class'] = 'form-select'
            elif isinstance(widget, forms.Textarea):
                widget.attrs['class'] = 'form-control'
                widget.attrs['rows'] = 3
            else:
                widget.attrs['class'] = 'form-control'
            if field.required:
                field.widget.attrs.setdefault('required', 'required')
            if self.is_bound and field_name in self.errors:
                css = widget.attrs.get('class', '')
                widget.attrs['class'] = f'{css} is-invalid'.strip()


class CarForm(StyledModelForm):
    class Meta:
        model = Car
        fields = [
            'make', 'model', 'year', 'colour', 'mileage',
            'fuel_type', 'transmission', 'price', 'status', 'purchase_date',
        ]
        widgets = {
            'purchase_date': forms.DateInput(attrs={'type': 'date'}),
            'year': forms.NumberInput(attrs={'min': 1900, 'max': 2100}),
            'mileage': forms.NumberInput(attrs={'min': 0}),
            'price': forms.NumberInput(attrs={'min': '0.01', 'step': '0.01'}),
        }

    def clean_purchase_date(self):
        purchase_date = self.cleaned_data['purchase_date']
        if purchase_date > timezone.now().date():
            raise ValidationError('Purchase date cannot be in the future.')
        return purchase_date


class CustomerForm(StyledModelForm):
    class Meta:
        model = Customer
        fields = [
            'first_name', 'last_name', 'address', 'city',
            'postcode', 'phone', 'email',
        ]

    def clean_phone(self):
        return validate_uk_phone(self.cleaned_data['phone'])

    def clean_postcode(self):
        return validate_uk_postcode(self.cleaned_data['postcode'])

    def clean_email(self):
        email = self.cleaned_data['email']
        qs = Customer.objects.filter(email__iexact=email)
        if self.instance.pk:
            qs = qs.exclude(pk=self.instance.pk)
        if qs.exists():
            raise ValidationError('A customer with this email already exists.')
        return email


class StaffForm(StyledModelForm):
    class Meta:
        model = Staff
        fields = ['first_name', 'last_name', 'job_title', 'phone', 'email']

    def clean_phone(self):
        return validate_uk_phone(self.cleaned_data['phone'])

    def clean_email(self):
        email = self.cleaned_data['email']
        qs = Staff.objects.filter(email__iexact=email)
        if self.instance.pk:
            qs = qs.exclude(pk=self.instance.pk)
        if qs.exists():
            raise ValidationError('A staff member with this email already exists.')
        return email


class SaleForm(StyledModelForm):
    class Meta:
        model = Sale
        fields = [
            'car', 'customer', 'staff', 'sale_date',
            'sale_price', 'payment_method',
        ]
        widgets = {
            'sale_date': forms.DateInput(attrs={'type': 'date'}),
            'sale_price': forms.NumberInput(attrs={'min': '0.01', 'step': '0.01'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['car'].queryset = Car.objects.filter(status='Available')
        if self.instance.pk:
            self.fields['car'].queryset = Car.objects.filter(
                models.Q(status='Available') | models.Q(pk=self.instance.car_id)
            )

    def clean(self):
        cleaned_data = super().clean()
        car = cleaned_data.get('car')
        sale_date = cleaned_data.get('sale_date')

        if car:
            is_new_car = not self.instance.pk or self.instance.car_id != car.pk
            if is_new_car and car.status != 'Available':
                self.add_error('car', 'This car is not available for sale.')

            existing_sales = Sale.objects.filter(car=car)
            if self.instance.pk:
                existing_sales = existing_sales.exclude(pk=self.instance.pk)
            if is_new_car and existing_sales.exists():
                self.add_error('car', 'This car has already been sold.')

            if sale_date and sale_date > timezone.now().date():
                self.add_error('sale_date', 'Sale date cannot be in the future.')

            if sale_date and sale_date < car.purchase_date:
                self.add_error(
                    'sale_date',
                    'Sale date cannot be before the car purchase date.',
                )

        return cleaned_data


class ServiceForm(StyledModelForm):
    class Meta:
        model = Service
        fields = [
            'car', 'staff', 'service_date', 'service_type',
            'service_cost', 'notes',
        ]
        widgets = {
            'service_date': forms.DateInput(attrs={'type': 'date'}),
            'notes': forms.Textarea(attrs={'rows': 4}),
            'service_cost': forms.NumberInput(attrs={'min': '0', 'step': '0.01'}),
        }

    def clean_service_date(self):
        service_date = self.cleaned_data['service_date']
        if service_date > timezone.now().date():
            raise ValidationError('Service date cannot be in the future.')
        return service_date


class LoginForm(AuthenticationForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['username'].widget.attrs.update({
            'class': 'form-control',
            'placeholder': 'Username',
            'required': 'required',
        })
        self.fields['password'].widget.attrs.update({
            'class': 'form-control',
            'placeholder': 'Password',
            'required': 'required',
        })


class SearchForm(forms.Form):
    q = forms.CharField(
        required=False,
        max_length=100,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Search...',
            'maxlength': '100',
        })
    )


class ReportDateFilterForm(forms.Form):
    sale_date = forms.DateField(
        required=False,
        widget=forms.DateInput(attrs={'type': 'date', 'class': 'form-control'})
    )


class ReportStaffFilterForm(forms.Form):
    staff = forms.ModelChoiceField(
        queryset=Staff.objects.all(),
        required=False,
        widget=forms.Select(attrs={'class': 'form-select'}),
        empty_label='All Staff'
    )


class ReportCustomerFilterForm(forms.Form):
    customer = forms.ModelChoiceField(
        queryset=Customer.objects.all(),
        required=False,
        widget=forms.Select(attrs={'class': 'form-select'}),
        empty_label='Select Customer'
    )

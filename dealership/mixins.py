from django.contrib.auth.mixins import LoginRequiredMixin
from django.core.exceptions import PermissionDenied
from django.db.models.deletion import ProtectedError
from django.shortcuts import redirect
from django.contrib import messages


class RoleRequiredMixin(LoginRequiredMixin):
    """Mixin requiring user to have one of the specified roles."""

    required_roles = []

    def dispatch(self, request, *args, **kwargs):
        if not request.user.is_authenticated:
            return self.handle_no_permission()
        if request.user.is_superuser:
            return super(LoginRequiredMixin, self).dispatch(request, *args, **kwargs)
        profile = getattr(request.user, 'profile', None)
        if profile and (profile.is_admin or profile.role in self.required_roles):
            return super(LoginRequiredMixin, self).dispatch(request, *args, **kwargs)
        raise PermissionDenied('You do not have permission to access this page.')


class ManagerRequiredMixin(RoleRequiredMixin):
    required_roles = ['admin', 'manager']


class AdminRequiredMixin(RoleRequiredMixin):
    required_roles = ['admin']


class DeleteMessageMixin:
    """Handles delete POST correctly with success/error messages."""

    def delete(self, request, *args, **kwargs):
        self.object = self.get_object()
        obj_repr = str(self.object)
        try:
            self.before_delete()
            response = super().delete(request, *args, **kwargs)
            messages.success(
                request,
                getattr(self, 'delete_success_message', f'"{obj_repr}" deleted successfully.')
            )
            return response
        except ProtectedError:
            messages.error(
                request,
                f'Cannot delete "{obj_repr}" — it is linked to other records '
                f'(sales, services, etc.). Remove those links first.'
            )
            return redirect(self.get_success_url())

    def before_delete(self):
        """Hook for logic before deletion (override in subclass)."""
        pass


class SearchMixin:
    """Mixin for search functionality in list views."""

    search_fields = []

    def get_search_form(self):
        from .forms import SearchForm
        return SearchForm(self.request.GET)

    def get_search_query(self):
        form = self.get_search_form()
        if form.is_valid():
            return form.cleaned_data.get('q', '')
        return ''

    def apply_search(self, queryset):
        query = self.get_search_query()
        if not query or not self.search_fields:
            return queryset
        from django.db.models import Q
        q_objects = Q()
        for field in self.search_fields:
            q_objects |= Q(**{f'{field}__icontains': query})
        return queryset.filter(q_objects)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['search_form'] = self.get_search_form()
        context['search_query'] = self.get_search_query()
        return context

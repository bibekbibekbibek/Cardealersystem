from django.contrib.auth.models import User

from .models import UserProfile


def ensure_default_users(sender=None, **kwargs):
    """Create the default demo accounts if no users exist yet."""
    if User.objects.exists():
        return []

    created_users = []

    admin = User.objects.create_superuser(
        username='admin',
        email='admin@autodealer.com',
        password='admin123',
        first_name='System',
        last_name='Administrator',
    )
    admin.profile.role = 'admin'
    admin.profile.save()
    created_users.append(admin)

    manager = User.objects.create_user(
        username='manager',
        email='manager@autodealer.com',
        password='manager123',
        first_name='Sarah',
        last_name='Manager',
    )
    manager.profile.role = 'manager'
    manager.profile.save()
    created_users.append(manager)

    salesperson = User.objects.create_user(
        username='sales',
        email='sales@autodealer.com',
        password='sales123',
        first_name='Tom',
        last_name='Sales',
    )
    salesperson.profile.role = 'salesperson'
    salesperson.profile.save()
    created_users.append(salesperson)

    return created_users

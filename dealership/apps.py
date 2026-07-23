from django.apps import AppConfig
from django.db.models.signals import post_migrate


class DealershipConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'dealership'

    def ready(self):
        import dealership.signals  # noqa: F401
        from .auth_setup import ensure_default_users

        post_migrate.connect(
            ensure_default_users,
            sender=self,
            dispatch_uid='dealership.ensure_default_users',
        )

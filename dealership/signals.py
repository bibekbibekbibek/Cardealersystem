from django.db.models.signals import post_save
from django.dispatch import receiver
from django.contrib.auth.models import User
from .models import UserProfile, Sale, Car


@receiver(post_save, sender=User)
def create_user_profile(sender, instance, created, **kwargs):
    if created:
        role = 'admin' if instance.is_superuser else 'salesperson'
        UserProfile.objects.get_or_create(user=instance, defaults={'role': role})


@receiver(post_save, sender=User)
def save_user_profile(sender, instance, **kwargs):
    if hasattr(instance, 'profile'):
        instance.profile.save()


@receiver(post_save, sender=Sale)
def update_car_status_on_sale(sender, instance, created, **kwargs):
    """Business rule: When a car is sold, update its status to Sold."""
    if instance.car.status != 'Sold':
        Car.objects.filter(pk=instance.car_id).update(status='Sold')

from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import Training


@receiver(post_save, sender=Training)
def after_training_save(sender, instance, created, **kwargs):


    print(f'Создана новая тренировка: {instance.title}')



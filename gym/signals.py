from django.db.models.signals import m2m_changed, post_save
from django.dispatch import receiver
from .models import Training, TrainingHistory


@receiver(post_save, sender=Training)
def after_training_save(sender, instance, created, **kwargs):


    print(f'Создана новая тренировка: {instance.title}')


@receiver(m2m_changed, sender=Training.users.through)
def save_finished_training(sender, instance, action, reverse, pk_set, using, **kwargs):
    if action != 'pre_remove' or reverse:
        return

    active_trainings = sender.objects.using(using).select_for_update().filter(
        training_id=instance.pk,
        user_id__in=pk_set,
    )

    for active in active_trainings:
        TrainingHistory.objects.using(using).create(
            user_id=active.user_id,
            training=instance,
            title=instance.title,
        )



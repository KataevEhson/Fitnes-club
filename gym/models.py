from django.db import models
from django.contrib.auth.models import AbstractUser


class User(AbstractUser):
    phone = models.CharField()
    photo = models.ImageField(upload_to='profiles/')


class Category(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name


class Training(models.Model):
    title = models.CharField(max_length=100)
    description = models.TextField()
    price = models.IntegerField()
    image = models.ImageField(upload_to='trainings/')
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    users = models.ManyToManyField(User)

    def __str__(self):
        return self.title

    class Meta:
        permissions = [
            ('view training', 'Can view training list'),
            ('admin', 'only admin'),
        ]


class TrainingHistory(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    training = models.ForeignKey(Training, on_delete=models.CASCADE)
    title = models.CharField()


class ConfirmEmail(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    code = models.CharField(max_length=6)
    is_confirmed = models.BooleanField(default=False)

    def __str__(self):
        return self.user.username


class user_statistic(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    height = models.PositiveIntegerField()
    weight = models.FloatField()

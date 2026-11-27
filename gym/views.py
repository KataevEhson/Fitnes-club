from random import randint
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import Group
from django.core.mail import send_mail
from django.db.models import Q
from django.shortcuts import render, redirect
from .models import *


def register(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        phone = request.POST.get('phone')
        photo = request.FILES.get('photo')

        user = User.objects.create_user(
            username=username,
            email=email,
            password=password,
            phone=phone,
            photo=photo,
            is_active=False
        )


        code = str(randint(100000, 999999))
        ConfirmEmail.objects.create(user=user, code=code)
        send_mail(
            'Подтверждение почты',
            f'Твой код: {code}',
            'norep1y@softc1ub.tj',
            [user.email]
        )

        return redirect('confirm')

    return render(request, 'registration.html')






def confirm(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        code = request.POST.get('code')
        user = User.objects.filter(username=username).first()

        if ConfirmEmail.objects.filter(user=user, code=code):
            user.is_active = True
            user.save()

            group = Group.objects.get(name='view training')
            user.groups.add(group)

            login(request, user)

            return redirect('profile')

        return redirect('confirm')

    return render(request, 'confirm_email.html')


def signin(request):
    if request.method == 'POST':
        data = request.POST
        user = authenticate(
            request,
            username=data.get('username'),
            password=data.get('password'))

        if user is not None:
            group = Group.objects.get(name='view training')
            user.groups.add(group)

            login(request, user)

            return redirect('profile')

        return redirect('login')

    return render(request, 'login.html')


@login_required
def profile(request):
    trainings = Training.objects.select_related('category')
    is_admin = request.user.groups.filter(name='admin')

    return render(request, 'profile.html', {'trainings': trainings, 'is_admin': is_admin})


@login_required
def home(request):
    trainings = Training.objects.select_related('category')
    categories = Category.objects.all()
    is_admin = request.user.groups.filter(name='admin')

    return render(request, 'home.html', {'trainings': trainings, 'categories': categories, 'is_admin': is_admin})


@login_required
def search(request):
    text = request.GET.get('search')
    category = request.GET.get('category')

    trainings = Training.objects.select_related('category').filter(
        Q(title__icontains=text) | Q(description__icontains=text) | Q(category__name__icontains=text),
        category__name__icontains=category
    )



    categories = Category.objects.all()
    is_admin = request.user.groups.filter(name='admin')

    return render(request, 'home.html', {'trainings': trainings, 'categories': categories, 'is_admin': is_admin})


@login_required
def stats(request):
    statistic = user_statistic.objects.filter(user=request.user).first()

    if request.method == 'POST':
        user_statistic.objects.create(
            user=request.user,
            height=request.POST.get('height'),
            weight=request.POST.get('weight')
        )

        return redirect('stats')

    return render(request, 'statistics.html', {'statistic': statistic})






@login_required
def panel(request):
    if not request.user.groups.filter(name='admin'):
        return render(request, 'error.html')

    trainings = Training.objects.select_related('category')

    return render(request, 'admin_panel.html', {'trainings': trainings})


@login_required
def add(request):
    if not request.user.groups.filter(name='admin'):
        return render(request, 'error.html')

    if request.method == 'POST':
        data = request.POST

        Training.objects.create(
            title = data.get('title'),
            description = data.get('description'),
            price = data.get('price'),
            category_id = data.get('category'),
            image = request.FILES.get('image')
        )

        return redirect('panel')
    categories = Category.objects.all()

    return render(request, 'training_form.html', {'categories': categories})





@login_required
def edit(request, pk):
    if not request.user.groups.filter(name='admin'):
        return render(request, 'error.html')

    training = Training.objects.get(id=pk)

    if request.method == 'POST':
        data = request.POST

        training.title = data.get('title')
        training.description = data.get('description')
        training.price = data.get('price')
        training.category_id = data.get('category')
        training.image = request.FILES.get('image')

        training.save()


        return redirect('panel')
    categories = Category.objects.all()

    return render(request, 'training_form.html', {'training': training, 'categories': categories})


@login_required
def delete(request, pk):
    if not request.user.groups.filter(name='admin'):
        return render(request, 'error.html')

    training = Training.objects.get(id=pk)

    if request.method == 'POST':
        training.delete()

        return redirect('panel')

    return render(request, 'delete_training.html', {'training': training})


@login_required
def signout(request):
    if request.method == 'POST':
        logout(request)

        return redirect('login')

    return redirect('home')


@login_required
def exercises(request):
    trainings = Training.objects.filter(users=request.user)
    is_admin = request.user.groups.filter(name='admin')

    return render(request, 'active_exercises.html', {'trainings': trainings, 'is_admin': is_admin})




@login_required
def start(request, pk):
    if request.method == 'POST':
        training = Training.objects.get(id=pk)
        training.users.add(request.user)

    return redirect('exercises')



@login_required
def finish(request, pk):
    if request.method == 'POST':
        training = Training.objects.get(id=pk)

        training.users.remove(request.user)
        return training_history(request)

    return redirect('exercises')


def training_history(request):
    history = TrainingHistory.objects.filter(user = request.user)
    call = randint(100, 500)
    kilometrs = randint(1, 5)


    return render(request, 'training_result.html', {'history': history, 'calories': call, 'distance': kilometrs})


@login_required
def show_profile_history(request):
    history = TrainingHistory.objects.filter(user=request.user)
    return render(request, 'exercise_history.html', {'history': history})




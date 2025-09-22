import datetime
import os
from os import listdir
from django.http import HttpResponse
from django.shortcuts import render, reverse

import app
from app import apps


def home_view(request):
    template_name = 'app/home.html'
    # впишите правильные адреса страниц, используя
    # функцию `reverse`
    pages = {
        'Главная страница': reverse('home'),
        'Показать текущее время': reverse('time'),
        'Показать содержимое рабочей директории': reverse('workdir')
    }

    context = {
        'pages': pages
    }
    return render(request, template_name, context)


def time_view(request):
    current_time = datetime.datetime.now().time()
    msg = f'Текущее время: {current_time}'
    return HttpResponse(msg)


def workdir_view(request):
    # возвращает список файлов
    workdir = os.listdir('.')
    formatted_workdir = "<br>".join(workdir)
    return HttpResponse(formatted_workdir)

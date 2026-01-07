from django.shortcuts import render, redirect
from django.urls import reverse
import csv
from django.conf import settings
from django.core.paginator import Paginator


def index(request):
    return redirect(reverse('bus_stations'))


def bus_stations(request):
    # Получаем путь к CSV-файлу из настроек Django
    csv_file_path = settings.BUS_STATION_CSV

    # Читаем все строки CSV-файла в список словарей
    with open(csv_file_path, encoding='utf-8') as csvfile:
        reader = csv.DictReader(csvfile)
        stations = list(reader)

    # Создаём объект пагинатора: 10 станций на страницу
    paginator = Paginator(stations, 10)

    # Получаем номер текущей страницы из GET-параметра 'page'
    page_number = request.GET.get('page')

    # Получаем объект страницы (с защитой от неверных номеров)
    page_obj = paginator.get_page(page_number)

    # Передаём в шаблон список станций и объект страницы
    context = {
        'bus_stations': page_obj.object_list,
        'page': page_obj,
    }
    return render(request, 'stations/index.html', context)

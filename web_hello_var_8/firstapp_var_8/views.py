from django.shortcuts import render, redirect
import os
from django.conf import settings
from openpyxl import load_workbook

TABLICA_DIR = os.path.join(settings.BASE_DIR, 'firstapp_var_8', 'tablica')


def read_txt_file(filename):
    path = os.path.join(TABLICA_DIR, filename)
    result = []
    with open(path, encoding='utf-8') as f:
        for line in f:
            line = line.strip()
            if line:
                result.append(line.split(';'))
    return result


def read_xlsx_file(filename):
    path = os.path.join(TABLICA_DIR, filename)
    wb = load_workbook(path)
    ws = wb.active
    data = []
    for row in ws.iter_rows(values_only=True):
        data.append(list(row))
    return data

def tablica_txt(request):
    sportsmen = read_txt_file('sportsmen.txt')
    competitions = read_txt_file('competitions.txt')
    simple_data = {
        'title': 'Данные из текстовых файлов',
        'count_sportsmen': len(sportsmen),
        'count_competitions': len(competitions),
        'is_actual': True,
        'pi': 3.14,
        'year': 2024,
    }
    ranks_list = ['МС', 'КМС', '1 разряд', '2 разряд']
    sports_tuple = ('Футбол', 'Плавание', 'Лёгкая атлетика')
    stats_dict = {
        'Футбол': 2,
        'Плавание': 2,
        'Лёгкая атлетика': 2,
    }
    return render(request, 'tablica_txt.html', {
        'simple_data': simple_data,
        'sportsmen': sportsmen,
        'competitions': competitions,
        'ranks_list': ranks_list,
        'sports_tuple': sports_tuple,
        'stats_dict': stats_dict,
    })


def tablica_xlsx(request):
    data = read_xlsx_file('sportsmen.xlsx')
    headers = data[0]
    rows = data[1:]
    return render(request, 'tablica_xlsx.html', {
        'headers': headers,
        'rows': rows,
    })

SPORTSMEN = [
    {'id': 1, 'name': 'Иванов Иван', 'sport': 'Футбол', 'rank': 'КМС'},
    {'id': 2, 'name': 'Петров Пётр', 'sport': 'Плавание', 'rank': 'МС'},
    {'id': 3, 'name': 'Сидоров Сидор', 'sport': 'Лёгкая атлетика', 'rank': '1 разряд'},
]

SPORTS = [
    {'id': 1, 'name': 'Футбол'},
    {'id': 2, 'name': 'Плавание'},
    {'id': 3, 'name': 'Лёгкая атлетика'},
]

COMPETITIONS = [
    {'id': 1, 'name': 'Кубок города', 'year': 2024},
    {'id': 2, 'name': 'Чемпионат области', 'year': 2023},
]

def index(request):
    return render(request, 'index.html', {'title': 'Главная — Спортсмен'})

def sportsmen_list(request):
    return render(request, 'sportsmen_list.html', {'sportsmen': SPORTSMEN})

def sport_detail(request, sport_id):
    sport = next((s for s in SPORTS if s['id'] == sport_id), None)
    return render(request, 'sport_detail.html', {'sport': sport, 'sport_id': sport_id})

def sportsman_by_rank(request, rank_name):
    filtered = [s for s in SPORTSMEN if s['rank'] == rank_name]
    return render(request, 'rank_filter.html', {
        'rank_name': rank_name,
        'sportsmen': filtered,
    })

def competition_year(request, year):
    filtered = [c for c in COMPETITIONS if c['year'] == year]
    return render(request, 'competition_year.html', {
        'year': year,
        'competitions': filtered,
    })

def results_page(request, page=1):
    return render(request, 'results_page.html', {'page': page})

def search_sportsman(request):
    query = request.GET.get('q', '')
    rank = request.GET.get('rank', '')
    result = SPORTSMEN
    if query:
        result = [s for s in result if query.lower() in s['name'].lower()]
    if rank:
        result = [s for s in result if s['rank'] == rank]
    return render(request, 'search.html', {
        'query': query,
        'rank': rank,
        'sportsmen': result,
    })

def go_to_results(request):
    return redirect('results_page')
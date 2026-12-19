from django.shortcuts import render, redirect
import os
from django.conf import settings
from openpyxl import load_workbook
from django.http import HttpResponse
from openpyxl import load_workbook, Workbook
from .forms import SportsmanForm, RANKS_CHOICES, SPORTS_CHOICES
from .models import (
    Sport, SportRule, Rank, Sportsman,
    Competition, Participation, MedicalCard, TournamentResult
)
from .forms import (
    SportsmanForm, SportForm, RankForm, SportsmanModelForm,
    CompetitionForm, ParticipationForm, MedicalCardForm,
    SportV3Form, SportRuleForm, SportsmanV3Form, TournamentResultForm,
    RANKS_CHOICES, SPORTS_CHOICES
)



TABLICA_DIR = os.path.join(settings.BASE_DIR, 'firstapp_var_8', 'tablica')


def add_sportsman(request):
    if request.method == 'POST':
        form = SportsmanForm(request.POST)
        if form.is_valid():
            # Сохраняем данные в текстовый файл (дописываем в конец)
            path = os.path.join(TABLICA_DIR, 'sportsmen.txt')
            with open(path, 'a', encoding='utf-8') as f:
                f.write(
                    f"{form.cleaned_data['full_name']};"
                    f"{form.cleaned_data['sport']};"
                    f"{form.cleaned_data['rank']}\n"
                )
            # Передаём данные в сессию, чтобы показать на другой странице
            request.session['last_added'] = {
                'full_name': form.cleaned_data['full_name'],
                'age': form.cleaned_data['age'],
                'city': form.cleaned_data['city'],
                'sport': form.cleaned_data['sport'],
                'rank': form.cleaned_data['rank'],
                'competitions': form.cleaned_data['competitions'],
                'birth_date': str(form.cleaned_data['birth_date']) if form.cleaned_data['birth_date'] else '',
                'comment': form.cleaned_data['comment'],
            }
            return redirect('add_sportsman_success')  # GET-запрос
    else:
        form = SportsmanForm()

    return render(request, 'add_sportsman.html', {
        'form': form,
    })


def add_sportsman_success(request):
    last_added = request.session.get('last_added')
    if not last_added:
        return redirect('add_sportsman')
    return render(request, 'add_sportsman_success.html', {
        'data': last_added,
    })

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

# Вверх файла (к импортам) добавь get_object_or_404, модель и форму:
from django.shortcuts import render, redirect, get_object_or_404
from .models import Sport
from .forms import SportsmanForm, SportForm, RANKS_CHOICES, SPORTS_CHOICES


# --- ЗАДАЧА 2.1: CRUD для одной таблицы (Вид спорта) ---

# 1. Read (Чтение списка из БД)
def db_sport_list(request):
    sports = Sport.objects.all().order_by('id')
    return render(request, 'db_sport_list.html', {'sports': sports})


# 2. Create (Создание записи в БД)
def db_sport_create(request):
    if request.method == 'POST':
        form = SportForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('db_sport_list')
    else:
        form = SportForm()
    return render(request, 'db_sport_form.html', {'form': form, 'title': 'Добавить вид спорта'})


# 3. Update (Редактирование записи в БД)
def db_sport_update(request, pk):
    sport = get_object_or_404(Sport, pk=pk)
    if request.method == 'POST':
        form = SportForm(request.POST, instance=sport)
        if form.is_valid():
            form.save()
            return redirect('db_sport_list')
    else:
        form = SportForm(instance=sport)
    return render(request, 'db_sport_form.html', {'form': form, 'title': f'Редактировать: {sport.name}'})


# 4. Delete (Удаление записи из БД)
def db_sport_delete(request, pk):
    sport = get_object_or_404(Sport, pk=pk)
    if request.method == 'POST':
        sport.delete()
        return redirect('db_sport_list')
    return render(request, 'db_sport_confirm_delete.html', {'sport': sport})

# Обнови импорты в начале views.py:
from .models import Sport, Rank, Sportsman
from .forms import SportsmanForm, SportForm, RankForm, SportsmanModelForm, RANKS_CHOICES, SPORTS_CHOICES


# --- ЗАДАЧА 2.2: CRUD для связи 1 ко многим (Разряды -> Спортсмены) ---

# 1. Read: Список спортсменов и разрядов (+ фильтр по разряду)
def db_sportsman_list(request):
    rank_id = request.GET.get('rank')
    ranks = Rank.objects.all()
    sportsmen = Sportsman.objects.select_related('rank', 'sport').all().order_by('id')

    if rank_id:
        sportsmen = sportsmen.filter(rank_id=rank_id)

    return render(request, 'db_sportsman_list.html', {
        'sportsmen': sportsmen,
        'ranks': ranks,
        'selected_rank': rank_id,
    })


# Быстрое создание Разряда (чтобы было из чего выбирать в выпадающем списке)
def db_rank_create(request):
    if request.method == 'POST':
        form = RankForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('db_sportsman_list')
    else:
        form = RankForm()
    return render(request, 'db_sport_form.html', {
        'form': form,
        'title': 'Добавить разряд',
        'cancel_url': 'db_sportsman_list',
    })


# 2. Create: Создание спортсмена
def db_sportsman_create(request):
    if request.method == 'POST':
        form = SportsmanModelForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('db_sportsman_list')
    else:
        form = SportsmanModelForm()
    return render(request, 'db_sport_form.html', {
        'form': form,
        'title': 'Добавить спортсмена',
        'cancel_url': 'db_sportsman_list',
    })


# 3. Update: Редактирование спортсмена
def db_sportsman_update(request, pk):
    sportsman = get_object_or_404(Sportsman, pk=pk)
    if request.method == 'POST':
        form = SportsmanModelForm(request.POST, instance=sportsman)
        if form.is_valid():
            form.save()
            return redirect('db_sportsman_list')
    else:
        form = SportsmanModelForm(instance=sportsman)
    return render(request, 'db_sport_form.html', {
        'form': form,
        'title': f'Редактировать: {sportsman.full_name}',
        'cancel_url': 'db_sportsman_list',
    })


# 4. Delete: Удаление спортсмена
def db_sportsman_delete(request, pk):
    sportsman = get_object_or_404(Sportsman, pk=pk)
    if request.method == 'POST':
        sportsman.delete()
        return redirect('db_sportsman_list')
    return render(request, 'db_sportsman_confirm_delete.html', {'sportsman': sportsman})

# Обнови импорты в начале views.py:
from .models import Sport, Rank, Sportsman, Competition, Participation
from .forms import (
    SportsmanForm, SportForm, RankForm, SportsmanModelForm,
    CompetitionForm, ParticipationForm, RANKS_CHOICES, SPORTS_CHOICES
)


# --- ЗАДАЧА 2.3: Связь Многие ко многим (Спортсмены <-> Участие/Результаты <-> Соревнования) ---

def db_participation_list(request):
    competitions = Competition.objects.prefetch_related('participation_set__sportsman').all().order_by('-year', 'title')
    participations = Participation.objects.select_related('sportsman', 'competition').all().order_by('competition', 'place')
    return render(request, 'db_participation_list.html', {
        'competitions': competitions,
        'participations': participations,
    })


def db_competition_create(request):
    if request.method == 'POST':
        form = CompetitionForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('db_participation_list')
    else:
        form = CompetitionForm()
    return render(request, 'db_sport_form.html', {
        'form': form,
        'title': 'Добавить соревнование',
        'cancel_url': 'db_participation_list',
    })


def db_participation_create(request):
    if request.method == 'POST':
        form = ParticipationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('db_participation_list')
    else:
        form = ParticipationForm()
    return render(request, 'db_sport_form.html', {
        'form': form,
        'title': 'Записать спортсмена на соревнование (результат)',
        'cancel_url': 'db_participation_list',
    })


def db_participation_update(request, pk):
    item = get_object_or_404(Participation, pk=pk)
    if request.method == 'POST':
        form = ParticipationForm(request.POST, instance=item)
        if form.is_valid():
            form.save()
            return redirect('db_participation_list')
    else:
        form = ParticipationForm(instance=item)
    return render(request, 'db_sport_form.html', {
        'form': form,
        'title': f'Изменить результат: {item.sportsman.full_name}',
        'cancel_url': 'db_participation_list',
    })


def db_participation_delete(request, pk):
    item = get_object_or_404(Participation, pk=pk)
    if request.method == 'POST':
        item.delete()
        return redirect('db_participation_list')
    return render(request, 'db_participation_confirm_delete.html', {'item': item})

# В начале views.py:
from .models import Sport, Rank, Sportsman, Competition, Participation, MedicalCard
from .forms import (
    SportsmanForm, SportForm, RankForm, SportsmanModelForm,
    CompetitionForm, ParticipationForm, MedicalCardForm, RANKS_CHOICES, SPORTS_CHOICES
)

# --- ЗАДАЧА 2.4: Связь 1 к 1 (Спортсмен <-> Медицинская карта) на PostgreSQL ---

# 1. Read
def db_medcard_list(request):
    cards = MedicalCard.objects.select_related('sportsman').all().order_by('id')
    return render(request, 'db_medcard_list.html', {'cards': cards})

# 2. Create
def db_medcard_create(request):
    if request.method == 'POST':
        form = MedicalCardForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('db_medcard_list')
    else:
        form = MedicalCardForm()
    return render(request, 'db_sport_form.html', {
        'form': form,
        'title': 'Оформить медкарту спортсмена (1 к 1)',
        'cancel_url': 'db_medcard_list',
    })

# 3. Update
def db_medcard_update(request, pk):
    card = get_object_or_404(MedicalCard, pk=pk)
    if request.method == 'POST':
        form = MedicalCardForm(request.POST, instance=card)
        if form.is_valid():
            form.save()
            return redirect('db_medcard_list')
    else:
        form = MedicalCardForm(instance=card)
    return render(request, 'db_sport_form.html', {
        'form': form,
        'title': f'Редактировать медкарту: {card.sportsman.full_name}',
        'cancel_url': 'db_medcard_list',
    })

# 4. Delete
def db_medcard_delete(request, pk):
    card = get_object_or_404(MedicalCard, pk=pk)
    if request.method == 'POST':
        card.delete()
        return redirect('db_medcard_list')
    return render(request, 'db_medcard_confirm_delete.html', {'card': card})


# --- В НАЧАЛО ФАЙЛА views.py ДОБАВЬ ИМПОРТЫ ---
from .models import (
    Sport, SportRule, Rank, Sportsman,
    Competition, Participation, MedicalCard, TournamentResult
)
from .forms import (
    SportsmanForm, SportForm, RankForm, SportsmanModelForm,
    CompetitionForm, ParticipationForm, MedicalCardForm,
    SportV3Form, SportRuleForm, SportsmanV3Form, TournamentResultForm,
    RANKS_CHOICES, SPORTS_CHOICES
)

# --- В САМЫЙ НИЗ ФАЙЛА views.py ДОБАВЬ ПРЕДСТАВЛЕНИЯ ЗАДАЧИ 3 ---

def v3_results_list(request):
    results = TournamentResult.objects.select_related('sportsman', 'sport', 'sportsman__rank').all()
    sports = Sport.objects.all()

    sport_id = request.GET.get('sport')
    level = request.GET.get('level')
    query = request.GET.get('q', '').strip()

    if sport_id:
        results = results.filter(sport_id=sport_id)
    if level:
        results = results.filter(level=level)
    if query:
        results = results.filter(tournament_name__icontains=query)

    # Экспорт отфильтрованных данных в Excel (.xlsx)
    if request.GET.get('export') == '1':
        wb = Workbook()
        ws = wb.active
        ws.title = 'Протоколы выступлений'

        headers = ['ID', 'Турнир', 'Уровень', 'Дата', 'Время', 'Спортсмен', 'Разряд', 'Вид спорта', 'Место', 'Итоговый балл']
        ws.append(headers)

        for r in results:
            ws.append([
                r.id,
                r.tournament_name,
                r.get_level_display(),
                r.event_date.strftime('%d.%m.%Y') if r.event_date else '',
                r.start_time.strftime('%H:%M') if r.start_time else '',
                r.sportsman.full_name,
                r.sportsman.rank.code,
                r.sport.name,
                r.place,
                float(r.score),
            ])

        response = HttpResponse(
            content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'
        )
        response['Content-Disposition'] = 'attachment; filename="tournament_results.xlsx"'
        wb.save(response)
        return response

    return render(request, 'v3/results_list.html', {
        'results': results,
        'sports': sports,
        'levels': TournamentResult.TOURNAMENT_LEVEL_CHOICES,
        'selected_sport': sport_id,
        'selected_level': level,
        'query': query,
    })



# 2. ГЛАВНАЯ ТАБЛИЦА: Добавление протокола (Create с request.FILES)
def v3_result_create(request):
    if request.method == 'POST':
        form = TournamentResultForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('v3_results_list')
    else:
        form = TournamentResultForm()
    return render(request, 'v3/form.html', {
        'form': form,
        'title': 'Добавить протокол выступления',
        'cancel_url': 'v3_results_list',
    })


# 3. ГЛАВНАЯ ТАБЛИЦА: Редактирование протокола (Update)
def v3_result_update(request, pk):
    result = get_object_or_404(TournamentResult, pk=pk)
    if request.method == 'POST':
        form = TournamentResultForm(request.POST, request.FILES, instance=result)
        if form.is_valid():
            form.save()
            return redirect('v3_results_list')
    else:
        form = TournamentResultForm(instance=result)
    return render(request, 'v3/form.html', {
        'form': form,
        'title': f'Редактировать протокол: {result.tournament_name}',
        'cancel_url': 'v3_results_list',
    })


# 4. ГЛАВНАЯ ТАБЛИЦА: Удаление протокола (Delete)
def v3_result_delete(request, pk):
    result = get_object_or_404(TournamentResult, pk=pk)
    if request.method == 'POST':
        result.delete()
        return redirect('v3_results_list')
    return render(request, 'v3/confirm_delete.html', {
        'object_name': f'{result.tournament_name} ({result.sportsman.full_name})',
        'cancel_url': 'v3_results_list',
    })


# 5. СПРАВОЧНИКИ + СВЯЗЬ 1 К 1: Виды спорта (Sport), Регламенты (SportRule 1:1) и Спортсмены (Sportsman)
def v3_directories(request):
    sports = Sport.objects.select_related('rule').all().order_by('id')
    sportsmen = Sportsman.objects.select_related('rank', 'sport').all().order_by('id')
    return render(request, 'v3/directories.html', {
        'sports': sports,
        'sportsmen': sportsmen,
    })


# Добавление / редактирование Вида спорта (с эмблемой)
def v3_sport_create(request):
    if request.method == 'POST':
        form = SportV3Form(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('v3_directories')
    else:
        form = SportV3Form()
    return render(request, 'v3/form.html', {
        'form': form,
        'title': 'Добавить вид спорта (с эмблемой)',
        'cancel_url': 'v3_directories',
    })


def v3_sport_update(request, pk):
    sport = get_object_or_404(Sport, pk=pk)
    if request.method == 'POST':
        form = SportV3Form(request.POST, request.FILES, instance=sport)
        if form.is_valid():
            form.save()
            return redirect('v3_directories')
    else:
        form = SportV3Form(instance=sport)
    return render(request, 'v3/form.html', {
        'form': form,
        'title': f'Редактировать вид спорта: {sport.name}',
        'cancel_url': 'v3_directories',
    })


# Добавление / редактирование Регламента (связь 1 к 1 со Sport + файл)
def v3_rule_create(request):
    if request.method == 'POST':
        form = SportRuleForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('v3_directories')
    else:
        form = SportRuleForm()
    return render(request, 'v3/form.html', {
        'form': form,
        'title': 'Добавить регламент вида спорта (1 к 1)',
        'cancel_url': 'v3_directories',
    })


def v3_rule_update(request, pk):
    rule = get_object_or_404(SportRule, pk=pk)
    if request.method == 'POST':
        form = SportRuleForm(request.POST, request.FILES, instance=rule)
        if form.is_valid():
            form.save()
            return redirect('v3_directories')
    else:
        form = SportRuleForm(instance=rule)
    return render(request, 'v3/form.html', {
        'form': form,
        'title': f'Редактировать регламент: {rule.sport.name}',
        'cancel_url': 'v3_directories',
    })


# Добавление / редактирование Спортсмена (с фото и RadioSelect)
def v3_sportsman_create(request):
    if request.method == 'POST':
        form = SportsmanV3Form(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('v3_directories')
    else:
        form = SportsmanV3Form()
    return render(request, 'v3/form.html', {
        'form': form,
        'title': 'Добавить спортсмена (с фото)',
        'cancel_url': 'v3_directories',
    })


def v3_sportsman_update(request, pk):
    sportsman = get_object_or_404(Sportsman, pk=pk)
    if request.method == 'POST':
        form = SportsmanV3Form(request.POST, request.FILES, instance=sportsman)
        if form.is_valid():
            form.save()
            return redirect('v3_directories')
    else:
        form = SportsmanV3Form(instance=sportsman)
    return render(request, 'v3/form.html', {
        'form': form,
        'title': f'Редактировать спортсмена: {sportsman.full_name}',
        'cancel_url': 'v3_directories',
    })

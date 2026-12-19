from django.urls import path, re_path
from . import views
from django.urls import path, include


urlpatterns = [
    path('', views.index, name='index'),

    path('add-sportsman/', views.add_sportsman, name='add_sportsman'),
    path('add-sportsman/success/', views.add_sportsman_success, name='add_sportsman_success'),

    path('tablica/txt/', views.tablica_txt, name='tablica_txt'),
    path('tablica/xlsx/', views.tablica_xlsx, name='tablica_xlsx'),

    path('sportsmen/', views.sportsmen_list, name='sportsmen_list'),
    path('sport/<int:sport_id>/', views.sport_detail, name='sport_detail'),

    re_path(r'^rank/(?P<rank_name>[А-Яа-яA-Za-z]+)/$',
            views.sportsman_by_rank, name='sportsman_by_rank'),

    path('competition/<int:year>/', views.competition_year, name='competition_year'),

    path('results/', views.results_page, name='results_page'),
    path('results/<int:page>/', views.results_page, name='results_page_paged'),

    path('search/', views.search_sportsman, name='search_sportsman'),

    path('go-results/', views.go_to_results, name='go_to_results'),

    # Задача 2.1: CRUD Виды спорта (БД)
    path('db/sports/', views.db_sport_list, name='db_sport_list'),
    path('db/sports/create/', views.db_sport_create, name='db_sport_create'),
    path('db/sports/<int:pk>/edit/', views.db_sport_update, name='db_sport_update'),
    path('db/sports/<int:pk>/delete/', views.db_sport_delete, name='db_sport_delete'),

    # Задача 2.2: CRUD Спортсмены и Разряды (1 ко многим)
    path('db/sportsmen/', views.db_sportsman_list, name='db_sportsman_list'),
    path('db/ranks/create/', views.db_rank_create, name='db_rank_create'),
    path('db/sportsmen/create/', views.db_sportsman_create, name='db_sportsman_create'),
    path('db/sportsmen/<int:pk>/edit/', views.db_sportsman_update, name='db_sportsman_update'),
    path('db/sportsmen/<int:pk>/delete/', views.db_sportsman_delete, name='db_sportsman_delete'),

    # Задача 2.3: Многие ко многим (Соревнования и Участие/Результаты)
    path('db/participations/', views.db_participation_list, name='db_participation_list'),
    path('db/competitions/create/', views.db_competition_create, name='db_competition_create'),
    path('db/participations/create/', views.db_participation_create, name='db_participation_create'),
    path('db/participations/<int:pk>/edit/', views.db_participation_update, name='db_participation_update'),
    path('db/participations/<int:pk>/delete/', views.db_participation_delete, name='db_participation_delete'),

    # Задача 2.4: Связь 1 к 1 (Медкарты спортсменов на PostgreSQL)
    path('db/medcards/', views.db_medcard_list, name='db_medcard_list'),
    path('db/medcards/create/', views.db_medcard_create, name='db_medcard_create'),
    path('db/medcards/<int:pk>/edit/', views.db_medcard_update, name='db_medcard_update'),
    path('db/medcards/<int:pk>/delete/', views.db_medcard_delete, name='db_medcard_delete'),

    # Задача 3: Главная таблица протоколов (CRUD)
    path('v3/results/', views.v3_results_list, name='v3_results_list'),
    path('v3/results/create/', views.v3_result_create, name='v3_result_create'),
    path('v3/results/<int:pk>/edit/', views.v3_result_update, name='v3_result_update'),
    path('v3/results/<int:pk>/delete/', views.v3_result_delete, name='v3_result_delete'),

    # Задача 3: Справочники с рисунками и связью 1 к 1
    path('v3/directories/', views.v3_directories, name='v3_directories'),
    path('v3/sports/create/', views.v3_sport_create, name='v3_sport_create'),
    path('v3/sports/<int:pk>/edit/', views.v3_sport_update, name='v3_sport_update'),
    path('v3/rules/create/', views.v3_rule_create, name='v3_rule_create'),
    path('v3/rules/<int:pk>/edit/', views.v3_rule_update, name='v3_rule_update'),
    path('v3/sportsmen/create/', views.v3_sportsman_create, name='v3_sportsman_create'),
    path('v3/sportsmen/<int:pk>/edit/', views.v3_sportsman_update, name='v3_sportsman_update'),

]
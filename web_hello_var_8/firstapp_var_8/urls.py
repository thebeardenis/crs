from django.urls import path, re_path
from . import views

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
]
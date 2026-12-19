from django import forms
import os
from datetime import date
from django import forms
from django.core.exceptions import ValidationError
from .models import (
    Sport, SportRule, Rank, Sportsman,
    Competition, Participation, MedicalCard, TournamentResult
)
# Варианты для выбора
SPORTS_CHOICES = [
    ('Футбол', 'Футбол'),
    ('Плавание', 'Плавание'),
    ('Лёгкая атлетика', 'Лёгкая атлетика'),
    ('Баскетбол', 'Баскетбол'),
    ('Хоккей', 'Хоккей'),
    ('Волейбол', 'Волейбол'),
    ('Теннис', 'Теннис'),
    ('Бокс', 'Бокс'),
    ('Гимнастика', 'Гимнастика'),
]

RANKS_CHOICES = [
    ('МС', 'Мастер спорта (МС)'),
    ('КМС', 'Кандидат в мастера спорта (КМС)'),
    ('1 разряд', '1 разряд'),
    ('2 разряд', '2 разряд'),
    ('3 разряд', '3 разряд'),
]

COMPETITION_CHOICES = [
    ('Кубок города', 'Кубок города'),
    ('Чемпионат области', 'Чемпионат области'),
    ('Первенство района', 'Первенство района'),
    ('Кубок федерации', 'Кубок федерации'),
    ('Чемпионат России', 'Чемпионат России'),
]


class SportsmanForm(forms.Form):
    """Форма добавления спортсмена"""
    # Простые данные
    full_name = forms.CharField(
        label='ФИО спортсмена',
        max_length=100,
        widget=forms.TextInput(attrs={'placeholder': 'Иванов Иван Иванович'})
    )
    age = forms.IntegerField(
        label='Возраст',
        min_value=10,
        max_value=80,
        widget=forms.NumberInput(attrs={'placeholder': '25'})
    )
    city = forms.CharField(
        label='Город',
        max_length=50,
        required=False,
        widget=forms.TextInput(attrs={'placeholder': 'Москва'})
    )

    # Одиночный выбор
    sport = forms.ChoiceField(
        label='Вид спорта',
        choices=SPORTS_CHOICES,
        widget=forms.Select()
    )
    rank = forms.ChoiceField(
        label='Разряд',
        choices=RANKS_CHOICES,
        widget=forms.Select()
    )

    # Множественный выбор
    competitions = forms.MultipleChoiceField(
        label='Участие в соревнованиях',
        choices=COMPETITION_CHOICES,
        widget=forms.CheckboxSelectMultiple(),
        required=False
    )

    # Дополнительное простое поле — дата
    birth_date = forms.DateField(
        label='Дата рождения',
        widget=forms.DateInput(attrs={'type': 'date'}),
        required=False
    )

    # Комментарий
    comment = forms.CharField(
        label='Комментарий',
        widget=forms.Textarea(attrs={'rows': 3}),
        required=False
    )

from .models import Sport


class SportForm(forms.ModelForm):
    class Meta:
        model = Sport
        fields = ['name', 'is_team', 'description']
        widgets = {
            'name': forms.TextInput(attrs={'placeholder': 'Например: Футбол'}),
            'description': forms.Textarea(attrs={'rows': 3, 'placeholder': 'Краткое описание вида спорта'}),
        }

# Обнови импорт моделей в начале forms.py:
from .models import Sport, Rank, Sportsman


# В конец forms.py добавь:
class RankForm(forms.ModelForm):
    class Meta:
        model = Rank
        fields = ['code', 'title']
        widgets = {
            'code': forms.TextInput(attrs={'placeholder': 'КМС'}),
            'title': forms.TextInput(attrs={'placeholder': 'Кандидат в мастера спорта'}),
        }


class SportsmanModelForm(forms.ModelForm):
    class Meta:
        model = Sportsman
        fields = ['full_name', 'age', 'city', 'birth_date', 'rank', 'sport']
        widgets = {
            'full_name': forms.TextInput(attrs={'placeholder': 'Иванов Иван Иванович'}),
            'age': forms.NumberInput(attrs={'placeholder': '20'}),
            'city': forms.TextInput(attrs={'placeholder': 'Ярославль'}),
            'birth_date': forms.DateInput(attrs={'type': 'date'}),
        }

# Обнови импорт моделей в начале forms.py:
from .models import Sport, Rank, Sportsman, Competition, Participation


# В конец forms.py добавь:
class CompetitionForm(forms.ModelForm):
    class Meta:
        model = Competition
        fields = ['title', 'year', 'location']
        widgets = {
            'title': forms.TextInput(attrs={'placeholder': 'Кубок города'}),
            'year': forms.NumberInput(attrs={'placeholder': '2026'}),
            'location': forms.TextInput(attrs={'placeholder': 'Ярославль'}),
        }


class ParticipationForm(forms.ModelForm):
    class Meta:
        model = Participation
        fields = ['sportsman', 'competition', 'place', 'points']
        widgets = {
            'place': forms.NumberInput(attrs={'placeholder': '1'}),
            'points': forms.NumberInput(attrs={'step': '0.1', 'placeholder': '10.0'}),
        }

# В начале forms.py:
from .models import Sport, Rank, Sportsman, Competition, Participation, MedicalCard

# В конец forms.py:
class MedicalCardForm(forms.ModelForm):
    class Meta:
        model = MedicalCard
        fields = ['sportsman', 'policy_number', 'health_group', 'exam_date', 'is_admitted']
        widgets = {
            'policy_number': forms.TextInput(attrs={'placeholder': 'МС-123456'}),
            'health_group': forms.TextInput(attrs={'placeholder': 'Основная'}),
            'exam_date': forms.DateInput(attrs={'type': 'date'}),
        }

# --- В КОНЕЦ ФАЙЛА forms.py ДОБАВЬ ФОРМЫ ДЛЯ ЗАДАЧИ 3 ---

# 1. Форма справочника "Вид спорта" (с загрузкой рисунка/эмблемы)
class SportV3Form(forms.ModelForm):
    class Meta:
        model = Sport
        fields = ['name', 'is_team', 'emblem', 'description']
        widgets = {
            'name': forms.TextInput(attrs={'placeholder': 'Например: Биатлон'}),
            'description': forms.Textarea(attrs={'rows': 3, 'placeholder': 'Описание вида спорта'}),
        }

    def clean_name(self):
        name = self.cleaned_data['name'].strip()
        if len(name) < 3:
            raise ValidationError('Название вида спорта должно содержать минимум 3 символа.')
        if name.isdigit():
            raise ValidationError('Название вида спорта не может состоять только из цифр.')
        return name


# 2. Форма справочника "Регламент" (связь 1 к 1 со Sport + загрузка файла)
class SportRuleForm(forms.ModelForm):
    class Meta:
        model = SportRule
        fields = ['sport', 'federation', 'min_age', 'regulations_file', 'updated_at']
        widgets = {
            'sport': forms.Select(),  # Выбор из списка
            'federation': forms.TextInput(attrs={'placeholder': 'Федерация спорта России'}),
            'min_age': forms.NumberInput(attrs={'min': 5, 'max': 60}),
            'updated_at': forms.DateInput(attrs={'type': 'date'}),
        }

    def clean_updated_at(self):
        updated_at = self.cleaned_data.get('updated_at')
        if updated_at and updated_at > date.today():
            raise ValidationError('Дата утверждения регламента не может быть в будущем.')
        return updated_at

    def clean_regulations_file(self):
        file = self.cleaned_data.get('regulations_file')
        if file:
            ext = os.path.splitext(file.name)[1].lower()
            allowed_extensions = ['.pdf', '.doc', '.docx', '.txt']
            if ext not in allowed_extensions:
                raise ValidationError(f'Недопустимый формат файла ({ext}). Разрешены: PDF, DOC, DOCX, TXT.')
        return file


# 3. Форма справочника "Спортсмен" (с фото и выбором пола/разряда/вида спорта из списков)
class SportsmanV3Form(forms.ModelForm):
    class Meta:
        model = Sportsman
        fields = ['full_name', 'age', 'gender', 'city', 'birth_date', 'rank', 'sport', 'photo']
        widgets = {
            'full_name': forms.TextInput(attrs={'placeholder': 'Смирнов Алексей Петрович'}),
            'age': forms.NumberInput(attrs={'min': 6, 'max': 90}),
            'gender': forms.RadioSelect(),  # Выбор из списка (радиокнопки)
            'city': forms.TextInput(attrs={'placeholder': 'Ярославль'}),
            'birth_date': forms.DateInput(attrs={'type': 'date'}),
            'rank': forms.Select(),         # Выбор из списка
            'sport': forms.Select(),        # Выбор из списка
        }

    def clean_full_name(self):
        full_name = self.cleaned_data['full_name'].strip()
        if len(full_name.split()) < 2:
            raise ValidationError('Укажите как минимум Фамилию и Имя спортсмена.')
        return full_name


# 4. Форма главной (промежуточной) таблицы "Протокол выступления"
class TournamentResultForm(forms.ModelForm):
    class Meta:
        model = TournamentResult
        fields = [
            'sportsman', 'sport', 'tournament_name', 'level',
            'event_date', 'start_time', 'place', 'score',
            'protocol_file', 'archive_path'
        ]
        widgets = {
            'sportsman': forms.Select(),      # Выбор из списка №1
            'sport': forms.Select(),          # Выбор из списка №2
            'tournament_name': forms.TextInput(attrs={'placeholder': 'Кубок Верхней Волги'}),
            'level': forms.Select(),          # Выбор из списка №3 (choices)
            'event_date': forms.DateInput(attrs={'type': 'date'}),
            'start_time': forms.TimeInput(attrs={'type': 'time'}),
            'place': forms.NumberInput(attrs={'min': 1, 'max': 500}),
            'score': forms.NumberInput(attrs={'step': '0.01'}),
            'archive_path': forms.Select(),   # Выбор файла/директории из папки tablica
        }

    def clean_event_date(self):
        event_date = self.cleaned_data.get('event_date')
        if event_date and event_date > date.today():
            raise ValidationError('Дата выступления не может быть больше текущей даты.')
        return event_date

    def clean_tournament_name(self):
        name = self.cleaned_data['tournament_name'].strip()
        if len(name) < 4:
            raise ValidationError('Название турнира должно содержать минимум 4 символа.')
        return name

    def clean(self):
        cleaned_data = super().clean()
        place = cleaned_data.get('place')
        score = cleaned_data.get('score')

        if place and place <= 3 and (score is None or score <= 0):
            self.add_error('score', 'Для призового места (1–3) итоговый балл должен быть больше 0.')
        return cleaned_data

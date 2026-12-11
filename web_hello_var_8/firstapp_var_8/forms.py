from django import forms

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
import os
from django.db import models
from django.conf import settings
from django.core.validators import MinValueValidator, MaxValueValidator


# --- МОДЕЛИ ИЗ ЗАДАЧИ 2 (сохраняем работоспособность + расширяем для Задачи 3) ---

# Справочник 1: Вид спорта
class Sport(models.Model):
    name = models.CharField('Название вида спорта', max_length=100, unique=True)
    is_team = models.BooleanField('Командный вид', default=False)
    description = models.TextField('Описание', blank=True)
    # Новое поле для Задачи 3: рисунок/иконка вида спорта
    emblem = models.ImageField('Эмблема вида спорта', upload_to='sports_emblems/', null=True, blank=True)

    class Meta:
        verbose_name = 'Вид спорта'
        verbose_name_plural = 'Виды спорта'

    def __str__(self):
        return self.name


# Справочник 2 (Задача 3): Регламент и нормативы (связь 1 к 1 со справочником Sport)
class SportRule(models.Model):
    sport = models.OneToOneField(
        Sport,
        on_delete=models.CASCADE,
        related_name='rule',
        verbose_name='Вид спорта (1 к 1)'
    )
    federation = models.CharField('Спортивная федерация', max_length=150)
    min_age = models.PositiveIntegerField(
        'Минимальный возраст допуска',
        default=12,
        validators=[MinValueValidator(5), MaxValueValidator(60)]
    )
    # Тип поля: загрузка файла (PDF/DOCX с нормативами)
    regulations_file = models.FileField('Файл регламента (PDF/DOC)', upload_to='regulations/', null=True, blank=True)
    updated_at = models.DateField('Дата утверждения регламента')

    class Meta:
        verbose_name = 'Регламент вида спорта'
        verbose_name_plural = 'Регламенты видов спорта'

    def __str__(self):
        return f"Регламент: {self.sport.name} ({self.federation})"


class Rank(models.Model):
    code = models.CharField('Сокращение', max_length=20, unique=True)
    title = models.CharField('Полное название', max_length=100)

    class Meta:
        verbose_name = 'Разряд'
        verbose_name_plural = 'Разряды'

    def __str__(self):
        return f"{self.code} ({self.title})"


# Справочник 3: Спортсмен
class Sportsman(models.Model):
    GENDER_CHOICES = [
        ('M', 'Мужской'),
        ('F', 'Женский'),
    ]

    full_name = models.CharField('ФИО спортсмена', max_length=100)
    age = models.PositiveIntegerField('Возраст', validators=[MinValueValidator(6), MaxValueValidator(90)])
    gender = models.CharField('Пол', max_length=1, choices=GENDER_CHOICES, default='M')
    city = models.CharField('Город', max_length=50, blank=True)
    birth_date = models.DateField('Дата рождения', null=True, blank=True)
    # Новое поле для Задачи 3: фотография спортсмена
    photo = models.ImageField('Фото спортсмена', upload_to='sportsmen_photos/', null=True, blank=True)

    rank = models.ForeignKey(
        Rank,
        on_delete=models.PROTECT,
        related_name='sportsmen',
        verbose_name='Разряд'
    )
    sport = models.ForeignKey(
        Sport,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='sportsmen',
        verbose_name='Основной вид спорта'
    )

    class Meta:
        verbose_name = 'Спортсмен'
        verbose_name_plural = 'Спортсмены'

    def __str__(self):
        return f"{self.full_name} — {self.rank.code}"


class Competition(models.Model):
    title = models.CharField('Название соревнования', max_length=150)
    year = models.PositiveIntegerField('Год проведения')
    location = models.CharField('Место проведения', max_length=100, blank=True)
    participants = models.ManyToManyField(
        Sportsman,
        through='Participation',
        related_name='competitions',
        verbose_name='Участники'
    )

    class Meta:
        verbose_name = 'Соревнование'
        verbose_name_plural = 'Соревнования'

    def __str__(self):
        return f"{self.title} ({self.year})"


class Participation(models.Model):
    sportsman = models.ForeignKey(Sportsman, on_delete=models.CASCADE, verbose_name='Спортсмен')
    competition = models.ForeignKey(Competition, on_delete=models.CASCADE, verbose_name='Соревнование')
    place = models.PositiveIntegerField('Занятое место (результат)', null=True, blank=True)
    points = models.FloatField('Очки / баллы', default=0.0)

    class Meta:
        verbose_name = 'Участие в соревновании'
        verbose_name_plural = 'Участие в соревнованиях'
        unique_together = ('sportsman', 'competition')

    def __str__(self):
        place_str = f"{self.place} место" if self.place else "участник"
        return f"{self.sportsman.full_name} — {self.competition.title} ({place_str})"


class MedicalCard(models.Model):
    sportsman = models.OneToOneField(
        Sportsman,
        on_delete=models.CASCADE,
        related_name='medical_card',
        verbose_name='Спортсмен'
    )
    policy_number = models.CharField('Номер мед. полиса / страховки', max_length=30, unique=True)
    health_group = models.CharField('Группа здоровья', max_length=50, default='Основная')
    exam_date = models.DateField('Дата медосмотра')
    is_admitted = models.BooleanField('Допущен к соревнованиям', default=True)

    class Meta:
        verbose_name = 'Медицинская карта'
        verbose_name_plural = 'Медицинские карты'

    def __str__(self):
        status = 'Допущен' if self.is_admitted else 'Не допущен'
        return f"Медкарта: {self.sportsman.full_name} ({status})"


# --- ГЛАВНАЯ (ПРОМЕЖУТОЧНАЯ) ТАБЛИЦА ЗАДАЧИ 3 ---
# Содержит 2 связи многие-к-одному к справочникам (Sportsman и Sport) + дату, время, файл и выбор директории/файла

class TournamentResult(models.Model):
    TOURNAMENT_LEVEL_CHOICES = [
        ('city', 'Городской турнир'),
        ('region', 'Чемпионат области'),
        ('russia', 'Чемпионат России'),
        ('intl', 'Международные соревнования'),
    ]

    # Связь многие-к-одному №1 (к справочнику Спортсменов)
    sportsman = models.ForeignKey(
        Sportsman,
        on_delete=models.CASCADE,
        related_name='tournament_results',
        verbose_name='Спортсмен'
    )
    # Связь многие-к-одному №2 (к справочнику Видов спорта)
    sport = models.ForeignKey(
        Sport,
        on_delete=models.CASCADE,
        related_name='tournament_results',
        verbose_name='Вид спорта'
    )

    tournament_name = models.CharField('Название турнира', max_length=150)
    level = models.CharField('Уровень соревнований', max_length=20, choices=TOURNAMENT_LEVEL_CHOICES, default='city')

    # Типы полей: Дата и Время
    event_date = models.DateField('Дата выступления')
    start_time = models.TimeField('Время старта')

    # Числовые поля с валидаторами
    place = models.PositiveIntegerField(
        'Занятое место',
        validators=[MinValueValidator(1), MaxValueValidator(500)]
    )
    score = models.DecimalField('Итоговый балл / результат', max_digits=6, decimal_places=2, default=0.00)

    # Тип поля: Загрузка файла протокола
    protocol_file = models.FileField('Скан протокола / грамоты', upload_to='protocols/', null=True, blank=True)

    # Тип поля: Выбор файлов и директорий (указывает на папку tablica из 1 части)
    archive_path = models.FilePathField(
        'Файл архива из папки tablica',
        path=str(os.path.join(str(settings.BASE_DIR), 'firstapp_var_8', 'tablica')),
        allow_files=True,
        allow_folders=True,
        null=True,
        blank=True
    )

    class Meta:
        verbose_name = 'Протокол выступления'
        verbose_name_plural = 'Протоколы выступлений'
        ordering = ['-event_date', 'place']

    def __str__(self):
        return f"{self.tournament_name}: {self.sportsman.full_name} ({self.place} место)"

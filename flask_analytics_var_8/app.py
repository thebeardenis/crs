from flask import Flask, render_template, request
from flask_sqlalchemy import SQLAlchemy
import psycopg2

app = Flask(__name__)

DB_URI = 'postgresql://postgres:@localhost:5432/sports_db'
app.config['SQLALCHEMY_DATABASE_URI'] = DB_URI
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

class Sport(db.Model):
    __tablename__ = 'firstapp_var_8_sport'
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100))
    is_team = db.Column(db.Boolean)

class Sportsman(db.Model):
    __tablename__ = 'firstapp_var_8_sportsman'
    id = db.Column(db.Integer, primary_key=True)
    full_name = db.Column(db.String(100))
    age = db.Column(db.Integer)
    city = db.Column(db.String(50))

class TournamentResult(db.Model):
    __tablename__ = 'firstapp_var_8_tournamentresult'
    id = db.Column(db.Integer, primary_key=True)
    tournament_name = db.Column(db.String(150))
    event_date = db.Column(db.Date)
    place = db.Column(db.Integer)
    score = db.Column(db.Numeric(6, 2))
    sport_id = db.Column(db.Integer, db.ForeignKey('firstapp_var_8_sport.id'))
    sportsman_id = db.Column(db.Integer, db.ForeignKey('firstapp_var_8_sportsman.id'))

    sport = db.relationship('Sport', backref='results')
    sportsman = db.relationship('Sportsman', backref='results')


# 1. Чтение и фильтрация данных через ORM (Flask-SQLAlchemy)
@app.route('/')
def index():
    # Считываем параметры фильтра из GET-запроса
    city_filter = request.args.get('city', '').strip()
    sport_id = request.args.get('sport_id', '').strip()
    max_place = request.args.get('max_place', '').strip()

    # Фильтр для справочника спортсменов
    sportsmen_query = Sportsman.query
    if city_filter:
        sportsmen_query = sportsmen_query.filter(Sportsman.city.ilike(f'%{city_filter}%'))
    sportsmen = sportsmen_query.order_by(Sportsman.id).all()

    # Фильтр для главной таблицы протоколов
    results_query = TournamentResult.query
    if sport_id.isdigit():
        results_query = results_query.filter(TournamentResult.sport_id == int(sport_id))
    if max_place.isdigit():
        results_query = results_query.filter(TournamentResult.place <= int(max_place))
    results = results_query.order_by(TournamentResult.event_date.desc()).all()

    sports = Sport.query.order_by(Sport.name).all()

    return render_template(
        'index.html',
        sportsmen=sportsmen,
        sports=sports,
        results=results,
        city_filter=city_filter,
        sport_id=sport_id,
        max_place=max_place
    )


# 2. Чтение и фильтрация аналитики через сырой SQL (psycopg2)
@app.route('/analytics')
@app.route('/analytics')
def analytics():
    sport_id = request.args.get('sport_id', '').strip()
    sport_id_val = int(sport_id) if sport_id.isdigit() else None

    min_starts = request.args.get('min_starts', '').strip()
    min_starts_val = int(min_starts) if min_starts.isdigit() else 0

    all_sports = []
    sport_stats = []
    sportsman_stats = []
    try:
        conn = psycopg2.connect(
            dbname='sports_db',
            user='postgres',
            password='',
            host='localhost',
            port='5432'
        )
        cur = conn.cursor()

        # Список всех видов спорта для выпадающего списка в фильтре
        cur.execute("SELECT id, name FROM firstapp_var_8_sport ORDER BY name;")
        all_sports = cur.fetchall()

        # Аналитика 1: Статистика по выбранному виду спорта (или по всем)
        cur.execute("""
            SELECT s.name,
                   COUNT(tr.id) AS total_starts,
                   ROUND(COALESCE(AVG(tr.score), 0), 2) AS avg_score,
                   MIN(tr.place) AS best_place
            FROM firstapp_var_8_sport s
            LEFT JOIN firstapp_var_8_tournamentresult tr ON s.id = tr.sport_id
            WHERE (%s IS NULL OR s.id = %s)
            GROUP BY s.id, s.name
            HAVING COUNT(tr.id) >= %s
            ORDER BY total_starts DESC;
        """, (sport_id_val, sport_id_val, min_starts_val))
        sport_stats = cur.fetchall()

        # Аналитика 2: Рейтинг спортсменов (с учётом выбранного вида спорта)
        cur.execute("""
            SELECT sp.full_name,
                   sp.city,
                   COUNT(tr.id) AS tournaments_count,
                   ROUND(COALESCE(SUM(tr.score), 0), 2) AS total_score,
                   MIN(tr.place) AS best_place
            FROM firstapp_var_8_sportsman sp
            LEFT JOIN firstapp_var_8_tournamentresult tr
                   ON sp.id = tr.sportsman_id
                  AND (%s IS NULL OR tr.sport_id = %s)
            GROUP BY sp.id, sp.full_name, sp.city
            HAVING COUNT(tr.id) >= %s
            ORDER BY total_score DESC;
        """, (sport_id_val, sport_id_val, min_starts_val))
        sportsman_stats = cur.fetchall()

        cur.close()
        conn.close()
    except psycopg2.Error as e:
        print(f"Ошибка подключения к PostgreSQL: {e}")

    return render_template(
        'analytics.html',
        all_sports=all_sports,
        sport_stats=sport_stats,
        sportsman_stats=sportsman_stats,
        sport_id=sport_id,
        min_starts=min_starts
    )


if __name__ == '__main__':
    app.run(debug=True, port=5000)

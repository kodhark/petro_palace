from flask import Flask, render_template, request
from flask_caching import Cache

app = Flask(__name__)
cache = Cache(app, config={'CACHE_TYPE': 'simple'})

# Showcase rooms

rooms = [
    {
    "id": "london",
    "name_en": "London",
    "name_fr": "Londres",
    "capacity_en": "Up to 3 guests",
    "capacity_fr": "Jusqu’à 3 personnes",
    "rates": {
        "nightly": "7,000 CFA",
        "weekly": "35,000 CFA",
        "monthly": "135,000 CFA"
    },
    "description_en": (
        "Enjoy a serene and private stay in this fully air-conditioned apartment "
        "featuring a charming open-sky backyard with a mini garden — ideal for weekend getaways, "
        "family vacations, or relaxing moments with friends. Comfort, privacy, and a peaceful atmosphere await you."
    ),
    "description_fr": (
        "Profitez d’un séjour serein et privé dans cet appartement entièrement climatisé, "
        "doté d’une charmante cour arrière à ciel ouvert avec un mini jardin — idéal pour les escapades de week-end, "
        "les vacances en famille ou les moments de détente entre amis. Confort, intimité et atmosphère paisible vous attendent."
    ),
    "image": "images/rooms/london.jpg"
    },
    {
    "id": "amsterdam",
    "name_en": "Amsterdam",
    "name_fr": "Amsterdam",
    "capacity_en": "Up to 3 guests",
    "capacity_fr": "Jusqu’à 3 personnes",
    "rates": {
        "nightly": "7,000 CFA",
        "weekly": "35,000 CFA",
        "monthly": "135,000 CFA"
    },
    "description_en": (
        "This comfortable apartment features double entry access — a front living room door and a rear sliding exit "
        "for added convenience. Enjoy a private chill space and a spacious walk-in shower, perfect for a relaxing stay "
        "in a calm and practical setting."
    ),
    "description_fr": (
        "Cet appartement confortable dispose d’un double accès — une porte d’entrée côté salon et une sortie arrière coulissante "
        "pour plus de commodité. Profitez d’un espace privé pour vous détendre et d’une grande douche à l’italienne, "
        "parfait pour un séjour relaxant dans un cadre calme et pratique."
    ),
    "image": "images/rooms/amsterdam.jpg"
    },
    {
    "id": "istanbul",
    "name_en": "Istanbul",
    "name_fr": "Istanbul",
    "capacity_en": "Up to 4 guests",
    "capacity_fr": "Jusqu’à 4 personnes",
    "rates": {
        "nightly": "10,000 CFA",
        "weekly": "45,000 CFA",
        "monthly": "180,000 CFA"
    },
    "description_en": (
        "Located in a clean, quiet residence, this classic-style apartment is ideal for a honeymoon weekend or a family vacation. "
        "It offers a cozy, elegant atmosphere with the signature comfort of Istanbul living."
    ),
    "description_fr": (
        "Situé dans une résidence propre et calme, cet appartement de style classique est idéal pour un week-end de lune de miel "
        "ou des vacances en famille. Il offre une atmosphère chaleureuse et élégante avec le confort typique d’Istanbul."
    ),
    "image": "images/rooms/istanbul.jpg"
    },
    {
    "id": "marseille",
    "name_en": "Marseille",
    "name_fr": "Marseille",
    "capacity_en": "Up to 4 guests",
    "capacity_fr": "Jusqu’à 4 personnes",
    "rates": {
        "nightly": "10,000 CFA",
        "weekly": "45,000 CFA",
        "monthly": "180,000 CFA"
    },
    "description_en": (
        "Set in a clean and quiet residence, this spacious, classic-style apartment is perfect for private getaways, birthdays, "
        "or relaxing weekends. Enjoy the comfort and charm of Marseille living — ideal for unwinding in a peaceful atmosphere."
    ),
    "description_fr": (
        "Situé dans une résidence propre et calme, cet appartement spacieux de style classique est parfait pour des escapades privées, "
        "des anniversaires ou des week-ends de détente. Profitez du confort et du charme de Marseille — idéal pour se ressourcer "
        "dans une atmosphère paisible."
    ),
    "image": "images/rooms/marseille.jpg"
    }
]

import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart


from flask import Flask, render_template, request

# Make sure app is defined only once

app = Flask(__name__)


@app.route("/")
def home():
    lang = request.args.get("lang", "en")
    return render_template("home.html", lang=lang)

@app.route("/rooms", strict_slashes=False)
@cache.cached(timeout=300)  # cache for 5 minutes

def rooms_page():
    lang = request.args.get("lang", "en")
    return render_template("rooms.html", rooms=rooms, lang=lang)

@app.route("/menu", strict_slashes=False)
@cache.cached(timeout=300)

def menu_page():
    lang = request.args.get("lang", "en")
    return render_template("menu.html", lang=lang)


if __name__ == '__main__':
    app.run(debug=True)
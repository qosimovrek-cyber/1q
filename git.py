# 1-qator: Modulni chaqiramiz
import random
import time

# 2-30-qatorlar: Asosiy sozlamalar va funksiyalar
APP_NAME = "Random Master 300"
VERSION = "1.0.0"


def print_header():
    print("=" * 40)
    print(f"    {APP_NAME} v{VERSION}")
    print("=" * 40)


# 31-60-qatorlar: Tasodifiy sonlar generatori
def generate_random_integers(count=10):
    results = []
    for _ in range(count):
        results.append(random.randint(1, 1000))
    return results


def generate_random_floats(count=5):
    results = []
    for _ in range(count):
        results.append(round(random.uniform(1.0, 100.0), 2))
    return results


# 61-90-qatorlar: Tasodifiy tanlovlar
def pick_random_item(items_list):
    if not items_list:
        return None
    return random.choice(items_list)


def shuffle_my_list(items_list):
    shuffled = list(items_list)
    random.shuffle(shuffled)
    return shuffled


# 91-120-qatorlar: Parol generatori
def generate_secure_password(length=12):
    chars = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789!@#$%^&*"
    password = "".join(random.choice(chars) for _ in range(length))
    return password


# 121-150-qatorlar: Tasodifiy ranglar
def random_hex_color():
    color = "#{:06x}".format(random.randint(0, 0xFFFFFF))
    return color


# 151-180-qatorlar: Tasodifiy koordinatalar
def random_gps_coords():
    lat = round(random.uniform(-90.0, 90.0), 6)
    lon = round(random.uniform(-180.0, 180.0), 6)
    return (lat, lon)


# 181-210-qatorlar: Tasodifiy matn qismlari
WORDS_POOL = [
    "olma",
    "anor",
    "banan",
    "gilos",
    "shaftoli",
    "nok",
    "uzum",
    "tarvuz",
    "qovun",
    "anjir",
]


def generate_random_sentence(word_count=5):
    chosen = [random.choice(WORDS_POOL) for _ in range(word_count)]
    return " ".join(chosen).capitalize() + "."


# 211-240-qatorlar: Statistika va ehtimollik
def simulate_coin_flips(flips=100):
    outcasts = {"Bosh": 0, " Quyruq": 0}
    for _ in range(flips):
        res = random.choice(["Bosh", "Quyruq"])
        outcasts[res] += 1
    return outcasts


# 241-270-qatorlar: Tasodifiy viktorina elementlari
def get_random_quiz_question():
    questions = [
        {"q": "Python qaysi yilda yaratilgan?", "a": "1991"},
        {"q": "2 + 2 * 2 nechchi bo'ladi?", "a": "6"},
        {"q": "Yer sharining necha foizi suv?", "a": "71"},
    ]
    return random.choice(questions)


# 271-300-qatorlar: Dasturning asosiy ishga tushish qismi
if __name__ == "__main__":
    print_header()
    print("Tasodifiy butun sonlar:", generate_random_integers(5))
    print("Tasodifiy o'nlik sonlar:", generate_random_floats(3))
    print("Tasodifiy parol:", generate_secure_password(10))
    print("Tasodifiy rang:", random_hex_color())
    print("Tasodifiy GPS:", random_gps_coords())
    print("Tasodifiy jumla:", generate_random_sentence(4))
    print("Tanga tashlash statistikasi:", simulate_coin_flips(50))
    print("Dastur muvaffaqiyatli yakunlandi!")

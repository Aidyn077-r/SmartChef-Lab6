CATEGORIES = {
    "vegetables": ("Көкөністер", "Овощи"),
    "fruits": ("Жемістер", "Фрукты"),
    "dairy": ("Сүт өнімдері", "Молочные продукты"),
    "meat": ("Ет және балық", "Мясо и рыба"),
    "grains": ("Дәнді дақылдар", "Крупы"),
    "other": ("Басқа өнімдер", "Другие продукты"),
}

PRODUCTS = [
    ("potato", "vegetables", "Картоп", "Картофель"),
    ("carrot", "vegetables", "Сәбіз", "Морковь"),
    ("onion", "vegetables", "Пияз", "Лук"),
    ("tomato", "vegetables", "Қызанақ", "Помидор"),

    ("apple", "fruits", "Алма", "Яблоко"),
    ("banana", "fruits", "Банан", "Банан"),
    ("orange", "fruits", "Апельсин", "Апельсин"),
    ("pear", "fruits", "Алмұрт", "Груша"),

    ("milk", "dairy", "Сүт", "Молоко"),
    ("cheese", "dairy", "Ірімшік", "Сыр"),
    ("butter", "dairy", "Сары май", "Масло"),
    ("yogurt", "dairy", "Йогурт", "Йогурт"),

    ("chicken", "meat", "Тауық еті", "Курица"),
    ("beef", "meat", "Сиыр еті", "Говядина"),
    ("fish", "meat", "Балық", "Рыба"),
    ("lamb", "meat", "Қой еті", "Баранина"),

    ("rice", "grains", "Күріш", "Рис"),
    ("buckwheat", "grains", "Қарақұмық", "Гречка"),
    ("oats", "grains", "Сұлы", "Овсянка"),
    ("pasta", "grains", "Макарон", "Макароны"),

    ("egg", "other", "Жұмыртқа", "Яйцо"),
    ("beans", "other", "Үрмебұршақ", "Фасоль"),
    ("bread", "other", "Нан", "Хлеб"),
    ("oil", "other", "Өсімдік майы", "Растительное масло"),
]


def get_catalog(lang="kk"):
    index = 3 if lang == "ru" else 2
    return [
        {
            "id": p[0],
            "category": p[1],
            "name": p[index],
            "kk": p[2],
            "ru": p[3],
        }
        for p in PRODUCTS
    ]


def build_products(selected, extra="", lang="kk"):
    catalog = {
        p["id"]: p["name"]
        for p in get_catalog(lang)
    }

    names = [
        catalog[item]
        for item in dict.fromkeys(selected)
        if item in catalog
    ]

    if extra.strip():
        names.append(extra.strip())

    return ", ".join(names)

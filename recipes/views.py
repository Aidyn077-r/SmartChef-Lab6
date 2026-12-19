import json

from django.shortcuts import render, redirect, get_object_or_404
from django.views.decorators.http import require_POST

from .models import Recipe
from .recipe_format import validate, encode, decode
from .catalog import CATEGORIES, get_catalog, build_products


def language(r):
    if r.GET.get("lang") in ("kk", "ru"):
        r.session["lang"] = r.GET["lang"]
    return r.session.get("lang", "kk")


def provider(ingredients, lang):
    ru = lang == "ru"

    return json.dumps({
        "title": "Блюдо из выбранных продуктов (демо)"
        if ru else "Таңдалған өнімдерден тағам (демо)",

        "ingredients": [
            x.strip() for x in ingredients.split(",")
            if x.strip()
        ],

        "steps": [
            "Подготовьте продукты.",
            "Промойте и нарежьте овощи.",
            "Приготовьте продукты до готовности.",
            "Подавайте готовое блюдо."
        ] if ru else [
            "Өнімдерді дайындаңыз.",
            "Көкөністерді жуып, тураңыз.",
            "Өнімдерді толық піскенше дайындаңыз.",
            "Дайын тағамды ұсыныңыз."
        ]
    }, ensure_ascii=False)


def index(r):
    lang = language(r)
    error = False

    state = r.session.get("selection", {})
    selected = state.get("selected", [])
    extra = state.get("extra", "")
    minutes = state.get("minutes", 30)
    vegetarian = state.get("vegetarian", False)

    if r.method == "POST":
        selected = r.POST.getlist("selected_products")
        extra = r.POST.get("ingredients", "").strip()
        vegetarian = r.POST.get("vegetarian") == "on"

        try:
            minutes = int(r.POST.get("minutes", 30))
        except ValueError:
            minutes = 30

        r.session["selection"] = {
            "selected": selected,
            "extra": extra,
            "minutes": minutes,
            "vegetarian": vegetarian
        }

        if r.POST.get("action") == "language":
            new_lang = r.POST.get("lang")
            if new_lang in ("kk", "ru"):
                r.session["lang"] = new_lang
            return redirect("index")

        r.session.pop("draft", None)

        try:
            ingredients = build_products(
                selected, extra, lang
            )

            if not ingredients:
                raise ValueError("Empty products")

            if len(ingredients) > 1000:
                raise ValueError("Too long")

            if minutes not in (15, 30, 60):
                raise ValueError("Invalid time")

            if vegetarian and any(
                p in ("chicken", "beef", "fish", "lamb")
                for p in selected
            ):
                raise ValueError("Meat selected")

            data = validate(provider(ingredients, lang))

            r.session["draft"] = {
                "ingredients": ingredients,
                "minutes": minutes,
                "recipe": encode(data)
            }

        except Exception:
            error = True

    draft = r.session.get("draft") or {}

    categories = [
        {
            "id": key,
            "name": value[1] if lang == "ru" else value[0]
        }
        for key, value in CATEGORIES.items()
    ]

    return render(r, "recipes/index.html", {
        "lang": lang,
        "draft": draft,
        "data": decode(draft.get("recipe")),
        "error": error,
        "products": get_catalog(lang),
        "categories": categories,
        "selected": selected,
        "extra": extra,
        "minutes": minutes,
        "vegetarian": vegetarian
    })


@require_POST
def save(r):
    d = r.session.get("draft")

    if (
        isinstance(d, dict)
        and isinstance(d.get("recipe"), str)
        and d["recipe"].strip()
    ):
        Recipe.objects.create(
            ingredients=d.get("ingredients", ""),
            minutes=d.get("minutes", 30),
            recipe=d["recipe"]
        )

        r.session.pop("draft", None)

    return redirect("saved")


def saved(r):
    q = r.GET.get("q", "").strip()
    items = Recipe.objects.all().order_by("-id")

    if q:
        items = [
            item for item in items
            if q.casefold() in str(getattr(item, "title", "")).casefold()
            or q.casefold() in str(item.ingredients).casefold()
            or q.casefold() in str(decode(item.recipe)).casefold()
        ]

    return render(r, "recipes/saved.html", {
        "lang": language(r),
        "items": [(i, decode(i.recipe)) for i in items],
        "q": q
    })


def cooking(r, pk=None):
    lang = language(r)

    if pk is not None:
        raw = get_object_or_404(Recipe, pk=pk).recipe
    else:
        raw = (
            r.session.get("draft") or {}
        ).get("recipe")

    return render(r, "recipes/cooking.html", {
        "lang": lang,
        "data": decode(raw),
        "pk": pk
    })
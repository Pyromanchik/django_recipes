from django.shortcuts import render

DATA = {
    'omlet': {
        'яйца, шт': 2,
        'молоко, л': 0.1,
        'соль, ч.л.': 0.5,
    },
    'pasta': {
        'макароны, г': 0.3,
        'сыр, г': 0.05,
    },
    'buter': {
        'хлеб, ломтик': 1,
        'масло, г': 20,
        'сыр, ломтик': 1,
        'помидор, ломтик': 1,
    },
}

def home_view(request):
    return render(request, 'calculator/home.html', {'dishes': list(DATA.keys())})

def recipe_view(request, dish):
    recipe = DATA.get(dish)
    if not recipe:
        return render(request, 'calculator/index.html', {'recipe': {}})

    servings = request.GET.get('servings')
    multiplier = 1
    if servings:
        try:
            multiplier = int(servings)
            if multiplier <= 0:
                multiplier = 1
        except ValueError:
            multiplier = 1

    scaled_recipe = {k: v * multiplier for k, v in recipe.items()}
    context = {'recipe': scaled_recipe}
    return render(request, 'calculator/index.html', context)
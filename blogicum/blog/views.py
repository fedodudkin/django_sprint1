from typing import Union

from django.http import HttpResponse, HttpRequest, Http404
from django.shortcuts import render

# Можно лучше: Для того чтобы освежить в памяти тайпинг,
# предлагаем протайпить эту константу
posts: list[dict[str, Union[int, str]]] = [
    {
        'id': 0,
        'location': 'Остров отчаянья',
        'date': '30 сентября 1659 года',
        'category': 'travel',
        'text': '''Наш корабль, застигнутый в открытом море
                страшным штормом, потерпел крушение.
                Весь экипаж, кроме меня, утонул; я же,
                несчастный Робинзон Крузо, был выброшен
                полумертвым на берег этого проклятого острова,
                который назвал островом Отчаяния.''',
    },
    {
        'id': 1,
        'location': 'Остров отчаянья',
        'date': '1 октября 1659 года',
        'category': 'not-my-day',
        'text': '''Проснувшись поутру, я увидел, что наш корабль сняло
                с мели приливом и пригнало гораздо ближе к берегу.
                Это подало мне надежду, что, когда ветер стихнет,
                мне удастся добраться до корабля и запастись едой и
                другими необходимыми вещами. Я немного приободрился,
                хотя печаль о погибших товарищах не покидала меня.
                Мне все думалось, что, останься мы на корабле, мы
                непременно спаслись бы. Теперь из его обломков мы могли бы
                построить баркас, на котором и выбрались бы из этого
                гиблого места.''',
    },
    {
        'id': 2,
        'location': 'Остров отчаянья',
        'date': '25 октября 1659 года',
        'category': 'not-my-day',
        'text': '''Всю ночь и весь день шел дождь и дул сильный
                порывистый ветер. 25 октября.  Корабль за ночь разбило
                в щепки; на том месте, где он стоял, торчат какие-то
                жалкие обломки,  да и те видны только во время отлива.
                Весь этот день я хлопотал  около вещей: укрывал и
                укутывал их, чтобы не испортились от дождя.''',
    },
]
# Создаем словарь для эффективного поиска постов по id
posts_dict = {post['id']: post for post in posts}


def index(request: HttpRequest) -> HttpResponse:
    # Можно лучше:
    # Контекст и шаблон подставляем непосредственно в вызов,
    # чтобы не создавать одноразовые переменные
    return render(request, 'blog/index.html', {'posts': posts[::-1]})


def post_detail(request: HttpRequest, post_id: int) -> HttpResponse:
    # Guard block: проверяем, есть ли пост
    if post_id not in posts_dict:
        raise Http404(f'Пост с id {post_id} не найден')
    
    # Если пост есть — рендерим
    return render(request, 'blog/detail.html', {'post': posts_dict[post_id]})


def category_posts(request: HttpRequest, category_slug: str) -> HttpResponse:
    # Фильтруем посты по категории
    category_posts_list = [post for post in posts if post['category'] == category_slug]
    return render(request, 'blog/category.html',
                  {'category': category_slug, 'posts': category_posts_list})

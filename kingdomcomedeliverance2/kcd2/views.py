from django.http import HttpResponseNotFound, Http404, HttpResponseServerError
from django.shortcuts import render, get_object_or_404, redirect
from kcd2.forms import AddImageForm, DeleteImageForm
from kcd2.models import Images, Categories
import logging

logger = logging.getLogger('kcd2')

menu = [
    {'title': 'Добавить изображение', 'url': 'add_image'},
    {'title':'Удалить изображение', 'url': 'delete_image'}
]

def index(request):

    posts = Images.objects.all()
    data = {
        'title': 'Главная страница',
        'menu': menu,
        'posts': posts,
        'cat_selected': 0,
    }
    return render(request, 'kcd2/index.html', data)

def show_post(request, post_id):
    post = get_object_or_404(Images, pk=post_id)

    data = {
        'name': post.name,
        'menu': menu,
        'post': post,
        'cat_selected': 0,
    }

    return render(request, 'kcd2/post.html', data)

def add_image(request):
    if request.method == 'POST':
        form = AddImageForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            logger.info(f"Изображение '{form.cleaned_data['name']}' добавлено пользователем.")
            return redirect('home')
        else:
            name = form.cleaned_data.get('name')
            if form.has_error('name', 'max_length'):
                error = form.errors.as_data()['name'][0]
                limit = error.params.get('limit_value')
                logger.warning(f"Попытка добавить изображение c названием более {limit} символов")
            elif form.has_error('name', 'unique'):
                logger.warning(f"Попытка добавить изображение с существующим именем: {name}")
            elif form.has_error('path'):
                logger.warning("Попытка добавить файл, не являющийся изображением")
            else:
                logger.warning(f"Ошибка добавления изображения: {form.errors}")

    else:
        form = AddImageForm()

    data = {
        'menu': menu,
        'title': menu[0]['title'],
        'form': form
    }

    return render(request, 'kcd2/add_image.html', data)

def delete_image(request):
    if request.method == 'POST':
        form = DeleteImageForm(request.POST)
        if form.is_valid():
            name = form.cleaned_data['name']
            try:
                image = Images.objects.get(name=name)
                image.delete()
                logger.info(f"Изображение '{name}' удалено.")
                return redirect('home')
            except Images.DoesNotExist:
                logger.warning(f"Попытка удалить несуществующее изображение: '{name}'")
                return HttpResponseNotFound("Изображение не найдено.")
            except Exception as e:
                logger.error(f"Неожиданная ошибка при удалении изображения '{name}': {e}", exc_info=True)
                raise

    else:
        form = DeleteImageForm()

    data = {
        'menu': menu,
        'title': menu[1]['title'],
        'form': form
    }

    return render(request, 'kcd2/delete_image.html', data)

def show_category(request, cat_id):
    category = get_object_or_404(Categories, pk=cat_id)
    posts = Images.objects.filter(category=category)
    data = {
        'title': f'Рубрика {category.name}',
        'menu': menu,
        'posts': posts,
        'cat_selected': category.pk,
    }

    return render(request, 'kcd2/index.html', data)

def page_not_found(request, exception):
    if request.method == 'GET':
        logger.warning(f"404: Страница не найдена — {request.path}")
    return HttpResponseNotFound("Страница не найдена. Пожалуйста, вернитесь назад.")

def server_error(request):
    logger.error(f"500: Внутренняя ошибка сервера — путь: {request.path}")
    return HttpResponseServerError("Внутренняя ошибка сервера. Пожалуйста, попробуйте позже.")


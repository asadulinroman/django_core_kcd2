from django import template
from kcd2.models import Categories

register = template.Library()

@register.inclusion_tag('kcd2/list_categories.html')
def show_categories(cat_selected=0):
    cats = Categories.objects.all()
    return {'cats': cats, 'cat_selected': cat_selected}
from django.shortcuts import render

from cinema.models import Category


def category(request):
    categories = Category.objects.all()
    context = {'categories': categories}
    return render(request, 'category.html', context)

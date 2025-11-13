from django.shortcuts import render
from django.http import HttpResponse


def index(request):
    return render(request, 'blog/index.html')


def post_info(request, post_id):
    context = {
        'name': 'ABC',
        'usn': post_id,
        'details': f'ABC has usn #{post_id}',
    }

    return render(request, 'blog/post_info.html', context)

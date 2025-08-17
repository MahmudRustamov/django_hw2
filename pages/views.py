from django.shortcuts import render


def index_view(request):
    return render(request, 'index.html')


def contact_view(request):
    context = {
        'name': 'Mahmud',
        'surname': 'Rustamov',
        'age': 20,
        'location': 'Tashkent, Uzbekistan',
        'email': 'micoderr@gmail.com',
        'telegram': 'Mahmud_Rustamov',
        'phone': '7777'
    }
    return render(request, 'contact.html', context)

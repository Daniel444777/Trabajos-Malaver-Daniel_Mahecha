from django.shortcuts import render

def home(request):
    contexto = {
        'saludo': '¡Hola Django!',
        'lista_items': ['Python', 'Django', 'Templates']
    }
    return render(request, 'home.html', contexto)

def about(request):
    return render(request, 'about.html', {'titulo_principal': 'Acerca de'})

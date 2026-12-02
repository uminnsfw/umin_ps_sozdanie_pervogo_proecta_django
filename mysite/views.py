from django.shortcuts import render, HttpResponse

# шаг 12-14: главная страница
def index(request):
    return HttpResponse("<h1>Привет, МИР!</h1>")

# шаг 15
def second_page(request):
    return render(request, 'second_page.html')

# шаг 16
def page1(request):
    return render(request, 'page1.html')

def page2(request):
    return render(request, 'page2.html')

def page3(request):
    return render(request, 'page3.html')

def page4(request):
    return render(request, 'page4.html')

def page5(request):
    return render(request, 'page5.html')
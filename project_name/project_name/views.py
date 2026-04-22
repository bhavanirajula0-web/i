from django.http import HttpResponse
from django.http import JsonResponse
from django.shortcuts import render
def shopping_page(request):
    return HttpResponse('Hloo Students.')
def home_page(request):
    data={"name":"Bhavani","rollno":50}
    return JsonResponse(data)
def fun_name(request):
    return render(request,'index.html',{"name":"pooji"})
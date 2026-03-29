from django.shortcuts import render

# Create your views here.

def jinja_printing(request):
    d={'name':'Sriram','age':21,'gender':'male','Study':'Graduate','mobile':938164220}
    return render(request,'jinja_printing.html',d)
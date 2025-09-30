from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
def index(request):
    return render(request,'index.html',{})
def submit(request):
    query=request.GET['query']
    try:
        ans=eval(query)
        context={'ans':ans}
    except :
        context={'error':True}
    return render(request,'index.html',context)

from django.shortcuts import render

# Create your views here.
def airdraw(request):
    return render(request, 'airdraw/index.html')
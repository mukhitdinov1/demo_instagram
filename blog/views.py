from django.shortcuts import render,get_list_or_404

from .models import Instagram

def instagram_list(request):
    instagrams = Instagram.objects.all().order_by('-created_at')
    return render(request, 'blog/instagram_list.html',{'instagrams':instagrams})

def instagram_detail(request,slug):
    instagram = get_list_or_404(Instagram,slug=slug)
    return render(request,'blog/instagram_detail.html',{'instagram':instagram})


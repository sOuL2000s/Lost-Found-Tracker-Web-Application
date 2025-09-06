# items/views.py

from django.shortcuts import render, get_object_or_404
from .models import LostFoundItem

def item_list(request):
    items = LostFoundItem.objects.filter(is_resolved=False).order_by('-timestamp')
    context = {
        'items': items
    }
    return render(request, 'items/item_list.html', context)

def item_detail(request, pk):
    item = get_object_or_404(LostFoundItem, pk=pk)
    context = {
        'item': item
    }
    return render(request, 'items/item_detail.html', context)
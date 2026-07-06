from django.http import HttpResponse
def restaurant_view(request):
    return HttpResponse("Restaurant List")
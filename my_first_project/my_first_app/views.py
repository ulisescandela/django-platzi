from django.shortcuts import render

# Create your views here.
def my_view(request):
  carlist = [
    {"title": "Nissan"},
    {"title": "BMW"},
    {"title": "Mazda"},
  ]
  context = {
    "car_list": carlist
  }
  return render(request, "my_first_app/carlist.html", context)
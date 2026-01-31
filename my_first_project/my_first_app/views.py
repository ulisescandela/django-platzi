
from django.http import HttpResponse
from django.shortcuts import render
from django.views.generic import TemplateView
from my_first_app.models import Car, Profile, Author


# Create your views here.
def my_view(request):
    car_list = Car.objects.all()  

    context = {"car_list": car_list}
    return render(request, "my_first_app/carlist.html", context)

class CarListView(TemplateView):
    template_name = "my_first_app/carlist.html"

    def get_context_data(self):
        car_list = Car.objects.all()  
        context = {"car_list": car_list}
        return context

def my_test_view(request, *args, **kwargs):
    print(args)
    print(kwargs)
    return HttpResponse("")


def author_view(request, *args, **kwargs):
    print(args)
    print(kwargs)
    author_id = kwargs.get("id")
    author = Author.objects.get(id=author_id)  

    # Get Profile
    profile = Profile.objects.get(author_id=author_id) 
    website = profile.website
    biography = profile.biography

    return HttpResponse(
        f"Autor: {author} <br> Sitioweb: {website} <br> Biografía: {biography}"
    )

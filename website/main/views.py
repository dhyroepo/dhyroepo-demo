from django.http import HttpResponse
from django.shortcuts import render, redirect
from .models import Sandra, TutorialSeries, TutorialCategory
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login, logout, authenticate
from django.contrib import messages

# Create your views here.
def single_slug(request, single_slug):
    categories = [c.category_slug for c in TutorialCategory.objects.all()]
    if single_slug in categories:
        matching_series = TutorialSeries.objects.filter(tutorial_category__category_slug=single_slug)

        series_urls = {}
        for m in matching_series.all():
            part_one = Sandra.objects.filter(tutorial_series__tutorial_series=m.tutorial_series).earliest("tutorial_published")
            series_urls[m] = part_one.tutorial_slug

        return render(request,
                  "home.html",
                  {'part_ones': series_urls})

    tutorials = [t.category_slug for t in TutorialCategory.objects.all()]
    if single_slug in tutorials:
        return HttpResponse(f"{single_slug} is a category !")

def homepage(request):
    return render(request=request,
                  template_name="home.html",
                  context={'categories': TutorialCategory.objects.all})

def register(request):
    # user creation
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            username = form.cleaned_data.get('username')
            messages.success(request, f"Your account has been created, {username} !" )
            login(request, user)
            messages.info(request, "You are now able to log in.")
            return redirect('main:homepage')
        else:
            for msg in form.error_messages:
               messages.error(request, f"{msg}: {form.error_messages[msg]}")


    form = UserCreationForm
    return render(request,
                  "register.html",
                  context={'form': form})

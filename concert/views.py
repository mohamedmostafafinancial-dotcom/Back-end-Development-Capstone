import os
from urllib.parse import urlparse
import requests
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponseBadRequest
from django.views.decorators.http import require_POST
from .forms import LoginForm, SignUpForm
from .models import Concert, ConcertAttending

def index(request):
    return render(request, "index.html")

def signup(request):
    form = SignUpForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        login(request, form.save())
        return redirect("index")
    return render(request, "signup.html", {"form":form})

def login_view(request):
    form = LoginForm(request, data=request.POST or None)
    if request.method == "POST" and form.is_valid():
        login(request, form.get_user())
        return redirect("index")
    return render(request, "login.html", {"form":form})

@require_POST
def logout_view(request):
    logout(request)
    return redirect("index")

def catalogue(request, key, url):
    try:
        response = requests.get(url,timeout=5)
        response.raise_for_status()
        rows = response.json()
        if isinstance(rows,dict):
            rows = rows[key]
        if not isinstance(rows,list):
            raise ValueError()
        if key=="photos":
            for r in rows:
                if urlparse(r["pic_url"]).hostname=="dummyimage.com" and r["id"] in range(1,11):
                    r["pic_url"] = f"/static/tour/{r['id']}.png"
        return render(request, key+".html", {key:rows})
    except (requests.RequestException, ValueError, KeyError, TypeError):
        return render(request,key+".html",{"error":"Catalogue temporarily unavailable."},status=503)

def songs(request):
    return catalogue(request,"songs",os.getenv("SONGS_URL","http://127.0.0.1:5000/song"))

def photos(request):
    return catalogue(request,"photos",os.getenv("PICTURES_URL","http://127.0.0.1:8080/picture"))

@login_required
def concerts(request):
    states = dict(ConcertAttending.objects.filter(user=request.user).values_list("concert_id","attending"))
    rows = [{"concert":c,"status":states.get(c.pk,"-")} for c in Concert.objects.order_by("date")]
    return render(request,"concerts.html",{"concerts":rows})

@login_required
def concert_detail(request,id):
    obj = get_object_or_404(Concert,pk=id)
    status = obj.attendee.filter(user=request.user).values_list("attending",flat=True).first()
    return render(request,"concert_detail.html",{"concert_details":obj,"status":status or "-","attending_choices":ConcertAttending.AttendingChoices.choices})

@login_required
@require_POST
def concert_attendee(request):
    choice = request.POST.get("attendee_choice")
    key = request.POST.get("concert_id","")
    if choice not in ConcertAttending.AttendingChoices.values or not key.isdecimal():
        return HttpResponseBadRequest()
    concert = get_object_or_404(Concert,pk=key)
    ConcertAttending.objects.update_or_create(concert=concert,user=request.user,defaults={"attending":choice})
    return redirect("concerts")

from django.shortcuts import render,get_object_or_404
from .models import New,Category,Contact
from .forms import ContactForm
from django.http import HttpResponse
from django.views.generic import TemplateView,UpdateView,DeleteView,CreateView
from django.urls import reverse_lazy

def all_news(request):
    all_new=New.objects.filter(status=New.Status.Published)
    context={
        'news':all_new
    }
    return render(request,'news/all.html',context)
def detail(request, news):
    try:
        # new = get_object_or_404(New, slug=news, status=New.Status.Published)
        new = New.objects.get(slug=news, status=New.Status.Published)
        categoies= Category.objects.all()
        news= New.objects.all()

        context = {
            'new': new,
            'categories': categoies,
            'news': news

        }
        return render(request, 'news/one.html', context)
    except:
        context={}
        return render(request, 'news/404.html', context)

def home_page_view(request):
    categories=Category.objects.all()

    news= New.objects.filter(status=New.Status.Published)
    thelast_sport_news=New.objects.select_related("category").filter(status=New.Status.Published, category=5).order_by("-published_at")[0]
    sport_news = New.objects.select_related("category").filter(status=New.Status.Published, category=5).order_by("-published_at")[1:]
    thelast_jahon_news=New.objects.select_related("category").filter(status=New.Status.Published, category=6).order_by("-published_at")[0]
    jahon_news = New.objects.select_related("category").filter(status=New.Status.Published, category=6).order_by("-published_at")[1:]
    thelast_fantexnika_news=New.objects.select_related("category").filter(status=New.Status.Published, category=2).order_by("-published_at")[0]
    fantexnika_news = New.objects.select_related("category").filter(status=New.Status.Published, category=2).order_by("-published_at")[1:]
    thelast_ozbekiston_news=New.objects.select_related("category").filter(status=New.Status.Published, category=4).order_by("-published_at")[0]
    ozbekiston_news = New.objects.select_related("category").filter(status=New.Status.Published, category=4).order_by("-published_at")[1:]
    newt = New.objects.filter(status=New.Status.Published).order_by("-published_at")[:6]
    newx = New.objects.filter(status=New.Status.Published).order_by("-published_at")[:6]
    context={
        'categories':categories,
        'news':news,
        'thelast_sport_news': thelast_sport_news,
        'sport_news': sport_news,
        'thelast_jahon_news':thelast_jahon_news,
        'jahon_news':jahon_news,
        'thelast_fantexnika_news':thelast_fantexnika_news,
        'fantexnika_news':fantexnika_news,
        'thelast_ozbekiston_news':thelast_ozbekiston_news,
        'ozbekiston_news':ozbekiston_news,
        'newt': newt,
        'newx':newx
    }
    return render(request,'news/home.html',context)

def contact_us(request):
    form=ContactForm(request.POST or None)
    news = New.objects.all().filter(status=New.Status.Published)
    if request.method=="POST" and form.is_valid():
        form.save()
        return HttpResponse("Ma'lumotlaringiz muvafqiyatli yuborildi,rahamt!\n\n<a href='/'>ASOSIY SAHIFA</a>")
    context={
        'form':form,
        'news':news,
        }
    return render(request,'news/contact.html',context)
def categories(request):
    categories=Category.objects,all()
    context={
        'categories':categories
    }
    return render(request, 'news/catigories.html', context)
def category_news(request, name):
    category = get_object_or_404(Category, name__iexact=name)
    news = New.objects.filter(status=New.Status.Published, category=category)
    categories=Category.objects.all()
    context = {
        "category": category,
        "news": news,
        'categories': categories
    }
    return render(request, "news/catigory_news.html", context)
def for_base_html(request):
    categoies= Category.objects.all()
    news= New.objects.all()
    context={
        'categories': categoies,
        'news':news
    }
    return render(request, 'news/base.html',context)

class NewsUpdateView(UpdateView):
    model = New
    template_name = 'crud/update.html'
    fields = ('title','slug','body','image','status','category')
    context_object_name = 'Yangilik'

class NewsDeleteViews(DeleteView):
    model = New
    template_name = 'crud/delete.html'
    success_url = reverse_lazy('home_page_view')
    context_object_name = 'salom'

class NewsCreateView(CreateView):
    model = New
    template_name = 'crud/create.html'
    fields = ('title','slug','body','image','status','category')
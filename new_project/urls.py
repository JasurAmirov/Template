from django.urls import path

from .views import all_news,detail,home_page_view,contact_us,category_news,Category,\
    NewsUpdateView,NewsDeleteViews,NewsCreateView


urlpatterns=[
    path('news/<slug>/update/', NewsUpdateView.as_view(), name='update_news'),
    path('news/<slug>/delete/', NewsDeleteViews.as_view(), name='delete_news'),
    path('news/create/', NewsCreateView.as_view(), name='Create_news '),
    path('',home_page_view,name='home_page_view'),
    path('news/',all_news,name='all_news'),
    path('news/<slug:news>/',detail,name='detail'),
    path('contact-us/',contact_us, name='contact_us'),
    path('categories/', Category ,name='categories'),
    path('category_news/<str:name>',category_news, name='category_news'),
]
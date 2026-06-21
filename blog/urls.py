from django.urls import path
from blog.views import *

app_name = 'blog'

urlpatterns = [

    path('', normal_form),
    path('model/', model_form),
    path('register/', register),
    path('books/', book_list),
    path('add-book/', add_book),
    path('student-save/', student_save),
    path('student-manual/', student_manual),
    path('products/',product_test),

]
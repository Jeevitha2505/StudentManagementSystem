
# from django.contrib import admin
# from django.urls import path
# from myapp import views

# urlpatterns = [
#     path('admin/', admin.site.urls),
#     path("index",views.index_page),
#     path("display",views.display_page),
#     path("delete/<int:id>",views.delete_data),
#     path("update/<int:id>",views.update_data)

# ]

from django.contrib import admin
from django.urls import path
from myapp import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path("", views.index_page, name="home"),  # This makes http://127.0.0.1:8000/ work
    path("index", views.index_page, name="index"),
    path("display", views.display_page, name="display"),
    path("delete/<int:id>", views.delete_data, name="delete"),
    path("update/<int:id>", views.update_data, name="update"),
]


from django.urls import path
from .views import BlogsView, post_det, BlogsCreatView, BlogsEditView, BlogsDeleteView

urlpatterns = [
    path("", BlogsView.as_view(), name="home"),
    path("post/<int:pk>/", post_det.as_view(), name="post_det"),
    path("post/new/", BlogsCreatView.as_view(), name="new_post"),
    path("post/<int:pk>/update", BlogsEditView.as_view(), name="post_update"),
    path("post/<int:pk>/delete", BlogsDeleteView.as_view(), name="post_delete"),
]
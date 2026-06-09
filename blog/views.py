from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from .models import Post
from django.urls import reverse_lazy
from django.contrib.auth.mixins import LoginRequiredMixin 

class BlogsView(ListView):
    model = Post
    template_name = "home.html"
    context_object_name = 'posts'

class post_det(DetailView):
    model = Post
    template_name = "post_det.html"
    context_object_name = 'post'

class BlogsCreatView(LoginRequiredMixin, CreateView):
    model = Post
    template_name = "post_new.html"
    fields = ["title", "body"]
    def form_valid(self, form):
        form.instance.author = self.request.user
        return super().form_valid(form)

class BlogsEditView(UpdateView):
    model = Post
    template_name = "post_edit.html"
    fields = ["title", "body"]
class BlogsDeleteView(DeleteView):
    model = Post
    template_name = "post_delete.html"
    success_url = reverse_lazy("home")


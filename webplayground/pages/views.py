from django.shortcuts import render, get_object_or_404, get_list_or_404
from .models import Page
from django.views.generic.list import ListView
from django.views.generic.detail import DetailView
from django.views.generic.edit import CreateView, UpdateView, DeleteView
from django.urls import reverse, reverse_lazy
from .forms import PageForm
from django.contrib.admin.views.decorators import staff_member_required
from django .utils.decorators import method_decorator
from django.shortcuts import redirect
from django.conf import settings
import os
import requests
from django.core import serializers

class StaffRequiredMixin(object):
    """
    Este mixin requirira que el usuario sea miembro del staff
    """

# Create your views here.
class PageListView(ListView):
    model= Page

    def get_queryset(self, **kwargs):
       qs = super().get_queryset(**kwargs)
       return qs.filter(user=self.request.user.id)

class PageDetailView(DetailView):
    model= Page

class PageCreateView(CreateView):
    model = Page
    form_class = PageForm
    success_url = reverse_lazy('pages:pages')

    def form_valid(self, form):

        file = self.request.FILES['archivo']

        path = os.path.join(settings.MEDIA_ROOT, 'archivos', file.name)

        files = {'file': open(path, 'rb')}            

        url = 'http://ec2-18-216-190-74.us-east-2.compute.amazonaws.com'

        resultado = requests.post(url=url, data={}, files=files)

        full_filename = os.path.join(settings.MEDIA_ROOT, 'archivos', file.name.replace('.mp3', '.awdaam'))
        with open(full_filename, 'wb+') as out:
            out.write(resultado.content)
            out.close()

        form.instance.user = self.request.user  
        return super().form_valid(form)
    

class PageUpdate(UpdateView):
    model = Page
    form_class = PageForm
    template_name_suffix = '_update_form'

    def get_success_url(self):
        return reverse_lazy('pages:update', args=[self.object.id]) + '?ok'

class  PageDelete(DeleteView):
    model = Page
    success_url = reverse_lazy('pages:pages')


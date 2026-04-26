from django.contrib.auth import login
from django.contrib.auth.forms import UserCreationForm

from django.urls import reverse_lazy
from django.views.generic import (
    TemplateView, ListView, DetailView,
    CreateView, UpdateView, DeleteView,
    FormView, RedirectView,
)
from django.views.generic.dates import (
    ArchiveIndexView, YearArchiveView, MonthArchiveView,
    WeekArchiveView, DayArchiveView, TodayArchiveView,
    DateDetailView,
)

from .models import Animal
from .forms import AnimalSearchForm


# ---------------------------------------------------------------------------
# SignUpView (ADDED — DO NOT MODIFY)
# ---------------------------------------------------------------------------
class SignUpView(CreateView):
    form_class = UserCreationForm
    template_name = 'registration/signup.html'
    success_url = reverse_lazy('animals:home')

    def form_valid(self, form):
        response = super().form_valid(form)
        login(self.request, self.object)
        return response

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['page_title'] = 'Create Account'
        return context


# ---------------------------------------------------------------------------
# RedirectView — redirects /zoo/ to the home page
# ---------------------------------------------------------------------------
class ZooRedirectView(RedirectView):
    permanent = False
    pattern_name = 'animals:home'


# ---------------------------------------------------------------------------
# TemplateView — Home / landing page
# ---------------------------------------------------------------------------
class HomeView(TemplateView):
    template_name = 'animals/home.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['page_title'] = 'Welcome to the Zoo'
        context['total_animals'] = Animal.objects.count()
        context['captive_count'] = Animal.objects.filter(born_in_captivity=True).count()
        context['wild_count'] = Animal.objects.filter(born_in_captivity=False).count()
        return context


# ---------------------------------------------------------------------------
# ListView — All animals
# ---------------------------------------------------------------------------
class AnimalListView(ListView):
    model = Animal
    template_name = 'animals/animal_list.html'
    context_object_name = 'animals'
    paginate_by = 5

    def get_queryset(self):
        return Animal.objects.all()

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['page_title'] = 'All Animals'
        context['total_count'] = Animal.objects.count()
        return context


# ---------------------------------------------------------------------------
# DetailView — Single animal
# ---------------------------------------------------------------------------
class AnimalDetailView(DetailView):
    model = Animal
    template_name = 'animals/animal_detail.html'
    context_object_name = 'animal'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        animal = self.get_object()
        context['page_title'] = f'Animal: {animal.name}'
        context['is_elderly'] = animal.age > 15
        context['weight_category'] = self._weight_category(animal.weight)
        return context

    @staticmethod
    def _weight_category(weight):
        if weight < 10:
            return 'Small'
        elif weight < 100:
            return 'Medium'
        elif weight < 500:
            return 'Large'
        return 'Very Large'


# ---------------------------------------------------------------------------
# CreateView
# ---------------------------------------------------------------------------
class AnimalCreateView(CreateView):
    model = Animal
    fields = ['name', 'age', 'weight', 'born_in_captivity', 'date_added']
    template_name = 'animals/animal_form.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['page_title'] = 'Add New Animal'
        context['form_action'] = 'Create'
        return context


# ---------------------------------------------------------------------------
# UpdateView
# ---------------------------------------------------------------------------
class AnimalUpdateView(UpdateView):
    model = Animal
    fields = ['name', 'age', 'weight', 'born_in_captivity', 'date_added']
    template_name = 'animals/animal_form.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['page_title'] = f'Edit: {self.object.name}'
        context['form_action'] = 'Update'
        return context


# ---------------------------------------------------------------------------
# DeleteView
# ---------------------------------------------------------------------------
class AnimalDeleteView(DeleteView):
    model = Animal
    template_name = 'animals/animal_confirm_delete.html'
    success_url = reverse_lazy('animals:animal-list')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['page_title'] = f'Delete: {self.object.name}'
        return context


# ---------------------------------------------------------------------------
# Search
# ---------------------------------------------------------------------------
class AnimalSearchView(FormView):
    template_name = 'animals/animal_search.html'
    form_class = AnimalSearchForm

    def get_form_kwargs(self):
        kwargs = super().get_form_kwargs()
        if self.request.method == 'GET' and self.request.GET:
            kwargs['data'] = self.request.GET
        return kwargs

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['page_title'] = 'Search Animals'
        context['results'] = None
        context['search_performed'] = False

        form = context['form']
        if self.request.GET and form.is_valid():
            queryset = Animal.objects.all()
            data = form.cleaned_data

            if data.get('name'):
                queryset = queryset.filter(name__icontains=data['name'])

            context['results'] = queryset
            context['result_count'] = queryset.count()
            context['search_performed'] = True

        return context


# ---------------------------------------------------------------------------
# ArchiveIndexView
# ---------------------------------------------------------------------------
class AnimalArchiveIndexView(ArchiveIndexView):
    model = Animal
    date_field = 'date_added'
    template_name = 'animals/animal_archive.html'
    allow_empty = True


# ---------------------------------------------------------------------------
# YearArchiveView
# ---------------------------------------------------------------------------
class AnimalYearArchiveView(YearArchiveView):
    model = Animal
    date_field = 'date_added'
    template_name = 'animals/animal_archive_year.html'
    make_object_list = True
    allow_empty = True


# ---------------------------------------------------------------------------
# MonthArchiveView
# ---------------------------------------------------------------------------
class AnimalMonthArchiveView(MonthArchiveView):
    model = Animal
    date_field = 'date_added'
    template_name = 'animals/animal_archive_month.html'
    month_format = '%m'
    allow_empty = True


# ---------------------------------------------------------------------------
# WeekArchiveView
# ---------------------------------------------------------------------------
class AnimalWeekArchiveView(WeekArchiveView):
    model = Animal
    date_field = 'date_added'
    template_name = 'animals/animal_archive_week.html'
    week_format = '%W'
    allow_empty = True


# ---------------------------------------------------------------------------
# DayArchiveView
# ---------------------------------------------------------------------------
class AnimalDayArchiveView(DayArchiveView):
    model = Animal
    date_field = 'date_added'
    template_name = 'animals/animal_archive_day.html'
    month_format = '%m'
    allow_empty = True


# ---------------------------------------------------------------------------
# TodayArchiveView
# ---------------------------------------------------------------------------
class AnimalTodayArchiveView(TodayArchiveView):
    model = Animal
    date_field = 'date_added'
    template_name = 'animals/animal_archive_day.html'
    allow_empty = True


# ---------------------------------------------------------------------------
# DateDetailView
# ---------------------------------------------------------------------------
class AnimalDateDetailView(DateDetailView):
    model = Animal
    date_field = 'date_added'
    template_name = 'animals/animal_detail.html'
    context_object_name = 'animal'
    month_format = '%m'
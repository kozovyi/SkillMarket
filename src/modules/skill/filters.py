import django_filters
from modules.skill.models import Skill, Category

class SkillFilter(django_filters.FilterSet):
    price = django_filters.NumberFilter()
    price_gt = django_filters.NumberFilter(field_name='price', lookup_expr='gt')
    price_lt = django_filters.NumberFilter(field_name='price', lookup_expr='lt')
    category__name = django_filters.CharFilter(field_name='category__name', lookup_expr='icontains')  

    class Meta:
        model = Skill
        fields = ['price','category',]

class CategoryFilter(django_filters.FilterSet):

    class Meta:
        model = Category
        fields = ['name', 'description',]


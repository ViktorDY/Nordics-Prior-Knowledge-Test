import django_filters
from Nordic_Test_App.models import *
from django import forms
from django.db.models import Count, Q
import ast

from .form_constants import *
from .helper_functions import *
from django.db.models.functions import Cast
from django.db.models import Case, When, Avg, IntegerField, F, Sum



from .chart_data import *

class ScoreFilterSet(django_filters.FilterSet):
    """
    A filter set for filtering `Score` data based on various criteria.

    This class provides custom filters to refine the dataset using parameters such as 
    institution, country, graduate year, electives, and math courses. Each filter corresponds 
    to a specific field or related model attribute.

    Filters:
        - `math_course_filter`: Filters students based on their enrolled math courses and excludes
          those with more advanced math courses.
        - `graduate_year_filter`: Filters students by their graduate year, including an option to filter
          for years 2023 and forward.
        - `institution_filter`: Filters students by their institution name.
        - `elective_filter`: Filters students by electives taken, with an option to exclude students 
          who took no electives.
        - `year_filter`: Filters data based on the year of the test.
        - `country_filter`: Filters students by their institution's country.

    """

    # the custom filters
    math_course_filter = django_filters.CharFilter(method = 'filter_math_course')
    graduate_year_filter = django_filters.CharFilter(method = 'filter_graduate_year')
    institution_filter = django_filters.CharFilter(method = 'filter_institution')
    elective_filter = django_filters.BaseInFilter(method = 'filter_electives')
    year_filter = django_filters.CharFilter(method = 'filter_test_year')
    country_filter = django_filters.CharFilter(method = 'filter_country')


    class Meta:
        model = Score
        fields = {}

    def filter_test_year(self, queryset,name,year):
        if year == EVERY_TEST_YEAR_OPTION:
            return queryset
        return queryset.filter(student__test__year = int(year))
    
    def filter_country(self, queryset, name, country):
        return queryset.filter(student__institution__country = country)
   
    def filter_electives(self, queryset,name, electives):
        """
        Filters the queryset of Score to include only students who have all specified electives
        or exclude students enrolled in any elective if `NO_ELECTIVE_OPTION` is selected.
        """
       
        if NO_ELECTIVE_OPTION in electives:
            return queryset.exclude(student__courses__type__name = 'elective')
        
        students_with_electives = Student.objects.annotate(
        matched_courses=Count('courses', filter=Q(courses__name__in=electives), distinct=True)
        ).filter(matched_courses=len(electives))
    
        return queryset.filter(student__in = students_with_electives)
        
        
    
        
    def filter_institution(self, queryset,name, institution):
        """Filters based on institution name"""
        return queryset.filter(student__institution__name = institution)
    
    
    def filter_math_course(self, queryset: Score, name, math_course):
        """
        Filters the queryset of Score based on the math course and excludes scores
        for students enrolled in more advanced math courses.
        """
        ranked_courses = getattr(self, 'ranked_courses', None)

        if ranked_courses is None:
            ranked_courses = []

        more_advanced_courses = courses_to_exclude(math_course, ranked_courses)

        # Filter scores for students enrolled in the given math course
        # and exclude those enrolled in more advanced courses
        filtered_scores = queryset.filter(
            student__courses__name=math_course
        ).exclude(
            student__courses__name__in=more_advanced_courses
        )

        return filtered_scores
    
    def filter_graduate_year(self, queryset, name, graduate_year):
        
        if graduate_year == YEAR_2023_AND_FORWARD_OPTION:
            graduate_years = list((
            Student.objects
            .annotate(graduate_year_int=Cast('graduate_year', IntegerField())) 
            .filter(graduate_year_int__gte=2023)  # Filter for years greater than 2023
            .values_list('graduate_year', flat=True) 
            .distinct())  
            )

            return queryset.filter(student__graduate_year__in = graduate_years)
        
        return queryset.filter(student__graduate_year = graduate_year)

   


def get_filtered_queryset(default_queryset:Score,filter_parameters:dict):
    """
    Filters the `Score` queryset based on the provided filter parameters.

    This function applies custom filters defined in the `ScoreFilterSet` class to refine
    the default queryset. The filters include criteria such as country, year, electives, 
    math courses, institution, and graduate year.

    Args:
        filter_parameters (dict): A dictionary containing filter criteria. The keys should 
            correspond to the available filter categories (e.g., 'country', 'year', 'electives') 
            and the values specify the filter conditions.

    Returns:
        QuerySet: A filtered queryset of `Score` objects based on the specified criteria.

    Note:
        - The function uses the `ScoreFilterSet` class to apply the specified filters.

    """

    # default queryset. Currently, we wish to remove students with universite experience
   
    
    filters = {
        'country': 'country_filter',
        'year':'test_year_filter',
        'electives':'elective_filter',
        'math_course':'math_course_filter',
        'institution':'institution_filter',
        'graduate_year':'graduate_year_filter'
    }

    filterset_filters = {}
    for category, filter in filters.items():
        if category in filter_parameters:
            filterset_filters[filter] = filter_parameters[category]
    
    
    if not filterset_filters:
        return default_queryset
    
    
    # filter with custom filterset class
    filterset = ScoreFilterSet(
        filterset_filters,
        queryset=default_queryset)
    
    if 'math_course_filter' in filterset_filters and 'country_filter' in filterset_filters:
        filterset.ranked_courses = RANKED_MATH_COURSES[filterset_filters['country_filter']]

    return filterset.qs


def filter_form_options_which_meets_threshold(country, year, form_options, default_queryset, minimum_queryset_length):
    """
    Filters form options to only include those whose number of students meets the minimum queryset length threshold

    Returns:
        dict: Filtered form options.
    """
    if not form_options:
        return {}

    if minimum_queryset_length <= 0:
        raise ValueError("minimum_queryset_length must be greater than 0")

   
    filtered_form_options = {category: [] for category in form_options}

    for category, values in form_options.items():
        for value in values:
            
            query_dict = {'country': country, 'year': year, category: value}

        
            try:
                filtered_queryset = get_filtered_queryset(default_queryset=default_queryset,filter_parameters=query_dict)
                distinct_count = filtered_queryset.values('student').distinct().count()
            except Exception as e:
                raise RuntimeError(f"Failed to fetch data for {category}: {value}") from e

            
            if distinct_count > minimum_queryset_length: # main logic
                filtered_form_options[category].append(value)

    return filtered_form_options



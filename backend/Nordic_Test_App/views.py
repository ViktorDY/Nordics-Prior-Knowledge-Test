
from Nordic_Test_App.utils.chart_data import *

from .models import *

from .utils.filters import *
from .utils.helper_functions import *

from django.db.models import Q

from rest_framework.response import Response
from rest_framework.decorators import api_view
from django.http import HttpResponse
from django.http import QueryDict
from Nordic_Test_App.utils.form_constants import *
from django.db.models.functions import Cast
import json



@api_view(['GET'])
def background_info(request):

    """
    A view that provides filtered background information.

    This view processes the request to return data for charts.
    Args:
        request (HttpRequest): The HTTP request object containing query parameters 
            for filtering the data.

    Returns:
        JsonResponse: A JSON object containing:
            chart_data (dict): Data for generating charts (values, titles etc)
    """


    filter_parameters = request.GET

    filtered_queryset = get_filtered_queryset(
        default_queryset=get_default_queryset(),
        filter_parameters=get_filter_params_from_response(filter_parameters))
    
    num_students = get_num_students(filtered_queryset)
    if num_students < MINIMUM_QUERYSET_LENGTH: 
        return error_message()
    
    country = request.GET.get('country') if request.GET.get('country') else ALL_COUNTRIES_LABEL
    year = request.GET.get('year') if request.GET.get('country') else EVERY_TEST_YEAR_OPTION

    background_info = get_background_data(
        scores=filtered_queryset,
        year = year,
        country = country)
    
    
    
    # I want to show info for every filter category which is not selected
    if filter_parameters.get('electives'):
       del background_info['electives']

    if filter_parameters.get('institution') or len(background_info['institutions']['x']) <= 1:
        
        del background_info['institutions']

    if filter_parameters.get('math_course'):
        del background_info['math_courses']
    
    
    
    return Response(background_info)

    


def error_message():
    """To be displayed if there are too few students to visualize the data
    Returns:
          JsonResponse: A JSON object containing error message
    """
    return Response({'error_message': f'Too few students to show.'})


@api_view(['GET'])
def general_results(request):
    """
    A view that provides filtered data for students across all programming topics.

    This view processes the request to return data for charts, 
    including the mean scores and the number of students for each topic.

    Args:
        request (HttpRequest): The HTTP request object containing query parameters 
            for filtering the data.

    Returns:
        JsonResponse: A JSON object containing:
            - chart_data (dict): Data for generating charts (values, titles etc).
            - mean_score (float): The average score for the selected topic.
            - student_count (int): The number of students in the filtered dataset.
    """
    filter_parameters = request.GET

    filtered_queryset = get_filtered_queryset(
        default_queryset=get_default_queryset(),
        filter_parameters=get_filter_params_from_response(filter_parameters))
    
    num_students = get_num_students(filtered_queryset)

    if num_students < MINIMUM_QUERYSET_LENGTH:
        return error_message()
    
    BIN_COUNT = 15
    test_years = list(filtered_queryset.values_list('student__test__year', flat=True).distinct())

    x,y = get_general_results_chart_data(
        scores=filtered_queryset,
        bin_count=BIN_COUNT,
        tasks = Task.objects.filter(test__year__in = test_years))

   
    country = filter_parameters.get('country') if filter_parameters.get('country') else ALL_COUNTRIES_LABEL
    year = filter_parameters.get('year') if filter_parameters.get('country') else EVERY_TEST_YEAR_OPTION
    
    chart_data = create_chart_response(
        x = x,
        y = y,
        title = [f"Student score distribution in {country} ({year})"],
        chart_type = 'histogram',
        x_label='Score',
        y_label='Students (%)'
    
    )
    
    
    mean_score = get_mean_score(
        scores=filtered_queryset,
        tasks = Task.objects.filter(test__year__in = test_years))

    stats = {
        'mean':mean_score,
        'num_students':num_students
    }

    return Response({
        "chart_data":chart_data,
        "stats":stats
    })


def get_filter_params_from_response(response):
    '''Converts the QueryDict filter parameters to a regular dict, makes testing easier as QueryDicts are non-mutable by default'''
    return {
        key: response.getlist(key) if len(response.getlist(key)) > 1 else response.get(key)
        for key in response.keys()
    }



@api_view(['GET'])
def countries_and_years(request):
    '''Provides the countries and test years to be displayed'''

    return Response(
        {
            'test_years':get_test_years(),
            'test_countries':get_test_countries()
         }
    )
    
@api_view(['GET'])
def topic_results(request):
    """
    A view that provides filtered data for students on each programming topic.

    This view processes the request to return data for charts, 
    including the mean scores and the number of students for each topic.

    Args:
        request (HttpRequest): The HTTP request object containing query parameters 
            for filtering the data.

    Returns:
        JsonResponse: A JSON object containing:
            - chart_data (dict): Data for generating charts (values, titles etc).
            - mean_score (float): The average score for the selected topic.
            - student_count (int): The number of students in the filtered dataset.
    """
    filter_parameters = request.GET
    filtered_queryset = get_filtered_queryset(
        default_queryset=get_default_queryset(),
        filter_parameters=get_filter_params_from_response(filter_parameters))

    num_students = get_num_students(filtered_queryset)

    if num_students < MINIMUM_QUERYSET_LENGTH:
        return error_message()
    
    test_years = list(filtered_queryset.values_list('student__test__year',flat=True).distinct())
  
    x,y = get_topic_results_chart_data(
        scores=filtered_queryset, 
        tasks=Task.objects.filter(test__year__in = test_years))

    country = filter_parameters.get('country') if filter_parameters.get('country') else ALL_COUNTRIES_LABEL
    year = filter_parameters.get('year') if filter_parameters.get('country') else EVERY_TEST_YEAR_OPTION

    chart_data = create_chart_response(
        x = x,
        y = y,
        title = f"Mean score for each programming topic in {country} ({year})",
        y_label='Mean score',
        x_label='Programming topic',
        chart_type = 'bar'
    )
   
    
    return Response({
        "chart_data":chart_data
    })


def hello_world(request):
    """A view to test if server is running"""
    return HttpResponse("Hello world!")

@api_view(['GET'])   
def form_data(request):
    """ A view that provides form data for a selection of filter categories 
    with a student count that matches the predefined minimum queryset length

    Args:
        request (HttP request): 

    Returns:
        _type_: api JSON response

    """

    response = request.GET
    year = response.get('year')
    country = response.get('country')

   
    # default form options
    
    form_options = {
        'graduate_year': get_graduate_year_options(),
        'electives':get_elective_form_options(country),
        'math_course':get_math_form_options(country),
        'institution':get_institution_options(country)
    }
  
    # form options with enough students
    filtered_form_options = filter_form_options_which_meets_threshold(
        country = country,
        year = year,
        form_options=form_options,
        default_queryset=get_default_queryset(),
        minimum_queryset_length=MINIMUM_QUERYSET_LENGTH
    )


    form_info = {
        'graduate_year':generate_form_info(filtered_form_options['graduate_year'],'High school graduate year'),
        'electives':generate_form_info(filtered_form_options['electives'], 'Elective course'),
        'math_course': generate_form_info(filtered_form_options['math_course'], 'Most advanced math course'), 
        'institution': generate_form_info(filtered_form_options['institution'], 'Institution')
    }

      
    return Response(form_info)
        

def generate_form_info(values,placeholder):
    """Generates values and placeholders for the form data 
        Returns:
            dict with values and placeholders
    """
    return {
        'values':values,
        'placeholder':placeholder,
       
    }


   



def get_elective_form_options(country):
    """Returns the distinct elective courses from the database for the input country"""
    return list(Course.objects.filter(country = country, type__name =  'elective').values_list('name', flat =  True)) + [NO_ELECTIVE_OPTION]

def get_math_form_options(country):
    """Returns the distinct mathcourses from the database for the input country. Currently, the norwegian courses are hardcoded
    as we only wish a selection of norwegian math courses to appear in form"""
    # Norway is hardcoded for now
    if country == 'Norway':
        return ['2P','S2','R1','R2']
    return list(Course.objects.filter(country = country, type__name =  'math').values_list('name', flat =  True))

def get_institution_options(country):
    """Returns the distinct institutions from the database for the input country"""
    return list(Institution.objects.filter(country = country).values_list('name', flat = True))

def get_test_years():
    """Returns the distinct test years from database as well as an option for all test years"""
    return [EVERY_TEST_YEAR_OPTION] + (list(Test.objects.values_list('year', flat = True).distinct()))
    

def get_test_countries():
    """Returns the distinct countries from the database"""
    return list(Institution.objects.values_list('country', flat=True).distinct())




def get_graduate_year_options():
    """Returs the graduate options for the form"""
    return list(Student.objects.exclude(graduate_year__isnull=True).values_list('graduate_year', flat=True).distinct()) + [YEAR_2023_AND_FORWARD_OPTION]


def get_default_queryset():
    """Returns the default queryset: the Score model with students without university experience"""
    return Score.objects.filter(
        student__university_experience = False
    )
   
    



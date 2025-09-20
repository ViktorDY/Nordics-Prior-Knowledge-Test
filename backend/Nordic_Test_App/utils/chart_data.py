
import statistics
import numpy as np
from Nordic_Test_App.models import *
from django.db.models import Sum, Avg, StdDev

from .form_constants import *

from .helper_functions import *

'''Contains helper functions to prepare chart data for the visualizations'''


def create_distribution_data(values, bin_count):
     
    """Creates histogram data
    Returns:
        dict: bins maps to its corresponding value (in percent)
    """
    if len(values) == 0:
        values = [0 for _ in range(bin_count)]
    total_count = len(values)

    # Get counts and bin edges with fixed range from 0 to 100
    counts, bins = np.histogram(values, bins=bin_count, range=[0,100])

    bins = [round(bin) for bin in bins]
    counts = [round((count / total_count) * 100, 1) for count in counts] # converts to percent
    
    return dict(zip(bins, counts))

def get_general_results_chart_data(scores:Score,bin_count:int, tasks:Task):
    
    """Generates histogram data for visualizing scores for students across all programming topics
    Args:
        scores (Score): QuerySet of scores for students.
        bin_count (int): number of bins in histogram
        tasks (Task): QuerySet of tasks.
    
    Returns: x and y coordinates"""
    
    if not tasks.exists() or not scores.exists():
        return [], []
    
   
    max_score = get_test_max_score(tasks=tasks)
    aggregated_scores = scores.values('student').annotate(total_score=Sum('score'))
    student_scores = {entry['student']: round((entry['total_score'] / max_score) * 100, 2) for entry in aggregated_scores}

    chart_data = create_distribution_data(list(student_scores.values()), bin_count)

    
    return chart_data.keys(),chart_data.values()
    


def get_topic_results_chart_data(scores: Score, tasks: Task):
    """
    Generates chart data for visualizing scores for each topic.

    Args:
        scores (Score): QuerySet of scores for students.
        tasks (Task): QuerySet of tasks.

    Returns:
        tuple: Two lists (x-coordinates and y-coordinates) for charting.
    """
    if not tasks.exists() or not scores.exists():
        return [], []

    # Prepare data for the chart
    topics = scores.values_list('topic__name', flat=True).distinct()
    chart_data = {
        topic.title(): round(get_topic_correctness_rate(topic_name=topic, scores=scores, tasks=tasks),2)
        for topic in topics
    }

    return chart_data.keys(), chart_data.values()
   


def create_chart_response(x, y, title,chart_type,x_label = None, y_label=None):
    """Helper function to generate dict with chart info"""
    return {
        'x':x,
        'y':y,
        'title':title,
        'x_label':x_label,
        'y_label':y_label,
        'chart_type':chart_type
    }



def calculate_student_count_percentage(filtered_queryset, total_count):
    "Calculates the percentage of total student in the filterered set"
    count = filtered_queryset.values('student').distinct().count()
    try:
        return round((count/total_count)*100,2)
    except ZeroDivisionError:
        return 0
    
def get_background_data(scores:Score, year, country):
    """Generates data for background info tab. It also defines which chart type that should be used"""

    total_count = scores.values('student').distinct().count() 
   
    MATH_COURSES = RANKED_MATH_COURSES[country]
    ELECTIVES = list(scores.filter(student__courses__type__name =  'elective').values_list('student__courses__name',flat = True).distinct())
    INSTITUTIONS =  list(scores.exclude(student__institution__name__isnull = True).values_list('student__institution__name', flat = True).distinct())
    

    title_prefix = f"Student proportions in {country} ({year}):"

  
  
    background_info = {}

    # electives
    elective_data =  [calculate_student_count_percentage(scores.filter(student__courses__name =  elective),total_count) for elective in ELECTIVES]
    background_info['electives'] = create_chart_response(
        x = ELECTIVES, 
        y = elective_data, 
        title=[title_prefix,"Elective courses from high school"], 
        chart_type='bar',
        x_label="Elective courses",
        y_label="Students (%)")

    # institution
    institution_data =  [calculate_student_count_percentage(scores.filter(student__institution__name = institution_name),total_count) for institution_name in INSTITUTIONS ]
    background_info['institutions'] = create_chart_response(
                x = INSTITUTIONS, 
                y=institution_data, 
                title=[title_prefix,"Institutions"], 
                chart_type='bar',
                x_label="Institutions",
                y_label="Students (%)")
    
    # math course
    
    math_course_data =  [calculate_student_count_percentage(scores.filter(student__courses__name = course_name),total_count) for course_name in MATH_COURSES ]
    background_info['math_courses'] = create_chart_response(
        x = MATH_COURSES, 
        y=math_course_data, 
        title=[title_prefix,"Math courses from high school"], 
        chart_type='bar',
        x_label="Math courses",
        y_label="Students (%)")
    
    # outside experience

    if country == 'Norway': # right now, we only track the outside experience from Norway
        outside_experience =  {
            'Yes':calculate_student_count_percentage(scores.filter(student__outside_experience =  True), total_count),
            'No':calculate_student_count_percentage(scores.filter(student__outside_experience =  False),total_count),
            'Not answered':calculate_student_count_percentage(scores.filter(student__outside_experience__isnull=True),total_count)
        }
        
        background_info['outside_experience'] = create_chart_response(
            x=outside_experience.keys(),
            y=outside_experience.values(),
            title=[title_prefix,"More than 30 hours programming experience outside of school?"], 
            chart_type = 'pie') #TODO change pie colors

    # difficulty
    
    difficulties = {
        'Easy': calculate_student_count_percentage(scores.filter(student__difficulty__in = ['Easy', 'Slightly easy', 'Very easy']),total_count),
        'Hard': calculate_student_count_percentage(scores.filter(student__difficulty__in = ['Slightly hard', 'Very hard', 'Hard']), total_count),
        'Neutral': calculate_student_count_percentage(scores.filter(student__difficulty = 'Neutral'),total_count),
        'Not answered':calculate_student_count_percentage(scores.filter(student__difficulty__isnull = True),total_count)
        }
    background_info['difficulty'] = create_chart_response(
        x=difficulties.keys(), 
        y=difficulties.values(),
        title=[title_prefix,"How difficult did the students find it?"], 
        chart_type='pie')

    return background_info









import statistics
from django.db.models import Sum, Avg, StdDev
from Nordic_Test_App.models import *



def courses_to_exclude(course:str, courses:list):
    '''For the math courses, we want to display only the most advanced math course. 

        This function returns the courses with a higher index in the list.'''
    
    if course not in courses:
        return []
    return [courses[i] for i in range(courses.index(course)+1, len(courses))]


def get_mean_score(scores:Score, tasks:Task):
    """Get mean score of the filtered queryset.

        The score is returned as a percent of the test max score
    """
    max_score = get_test_max_score(tasks=tasks)
    if max_score == 0 or not scores.exists() or not tasks.exists():
        return 0
    aggregated_scores = scores.values('student').annotate(total_score=Sum('score'))
    student_scores = {entry['student']: ((entry['total_score'] / max_score) * 100) for entry in aggregated_scores}
    mean_score = statistics.mean(student_scores.values()) 
    
    return round(mean_score,1)

def get_topic_max_score(tasks:Task,topic_name:str):
    """Returns the maximum possible score for a given topic."""
    return tasks.filter(topic__name=topic_name).aggregate(total=Sum('score'))['total']

def get_num_students(scores:Score):
    """Return number of distinct students from the Score table"""
    return scores.values('student').distinct().count()

def get_test_max_score(tasks:Task):
    """Get the max score by summing the score of the input tasks"""
    return tasks.aggregate(total_task_score=Sum('score'))['total_task_score']


def get_topic_correctness_rate(topic_name: str, scores: Score, tasks: Task):
    """
    Calculates the correctness rate for a specific topic.

    Args:
        topic_name (str): The name of the topic.
        scores (Score): QuerySet of scores for students.
        tasks (Task): QuerySet of tasks.

    Returns:
        float: The correctness rate as a percentage.
    """
    # Calculate the maximum possible score for the topic
    topic_max_score = get_topic_max_score(tasks=tasks, topic_name=topic_name)
    
    if topic_max_score == 0:
        return 0  # Avoid division by zero
    
    if not scores.exists() or not tasks.exists():
        return 0

    # Get the mean score for the topic
    topic_scores = scores.filter(topic__name=topic_name)
    mean_score = topic_scores.aggregate(mean_score=Avg('score'))['mean_score']
    
    if mean_score is None:
        return 0  # No scores for the topic

    # Calculate and return correctness rate
    return (mean_score / topic_max_score) * 100




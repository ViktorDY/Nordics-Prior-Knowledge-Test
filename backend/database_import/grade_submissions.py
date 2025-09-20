
from Nordic_Test_App.models import *
from django.db.models import Sum






def grade_answers(students, pre_graded:bool = False, grading_condition:callable = None):

    """
    Assigns a score for each student for each programming topic based on their answers.

    This function evaluates the answers submitted by students for various tasks, calculates
    their scores per topic, and stores the results in the database. 

    Args:
        students (QuerySet): A queryset of student objects whose answers will be graded.
        pre_graded (bool, optional): Indicates if the data is already pre-graded.
            - If `True`, a custom grading condition is applied.
            - If `False`, answers are graded based on correctness.
            Defaults to `False`.
        grading_condition (callable, optional): A custom grading function to be used 
            if `pre_graded` is `True`. This function takes an answer as input and returns
            a boolean indicating if the answer meets the condition.

    Returns:
        None: The function creates `Score` objects and saves them to the database.
    """


    student_answers = (StudentAnswer.objects.filter(student__in = students)
        .select_related('task__correct_answer')
        .values('student','answer', 'task__correct_answer', 'task__score', 'task__topic__name')
    )

    topic_scores = {}
    for entry in student_answers:
        student = entry['student']
        topic_name = entry['task__topic__name']
        task_score = entry['task__score']

        if student not in topic_scores:
            topic_scores[student] = {}

        if topic_name not in topic_scores[student]:
            topic_scores[student][topic_name] = 0
        
        # Sweden 2024 came pre-graded, e.g.
        if pre_graded:
            if grading_condition(entry['answer']):
                topic_scores[student][topic_name] += task_score
        else:
            if is_correct_answer(student_answer = entry['answer'], correct_answer = entry['task__correct_answer']):
                topic_scores[student][topic_name] += task_score
            

    scores = []
    for student in topic_scores:
        for topic_name, score in topic_scores[student].items():
            scores.append(
                Score(
                    student =  Student.objects.get(id = student), 
                    topic = Topic.objects.get(name = topic_name), 
                    score = score)
                )

    Score.objects.bulk_create(scores)
    

       

    
def is_correct_answer(student_answer, correct_answer):
    """
    Checks if two answers are equal, by normalizing them first.
    Normalizing: answers are lowered, stripped, converted to string, and casted to float if possible
    Returns: 
        True if answers are equal
    """

    # Normalizing the answers
    correct_answer = str(correct_answer).strip().lower()
    student_answer = str(student_answer).strip().lower()

    # Cast to float if possible (such that i.e 24.0 and 24 is handled the same)
    try:
       correct_answer = float(correct_answer)
       student_answer = float(student_answer)

    except ValueError:
        pass
   
    return student_answer == correct_answer


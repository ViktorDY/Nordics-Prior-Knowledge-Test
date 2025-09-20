from Nordic_Test_App.models import *
from django.urls import reverse, resolve
import json
from Nordic_Test_App.views import *

def add_tasks_from_json(data:json, test_year):
    '''Add the tasks and score from json with the structure of rubric 2024 to database'''
    try:

        for topic_name in data.keys():
            topic, _ = Topic.objects.get_or_create(name=topic_name)

            content = data[topic_name]
            task_score = content['score']
            test, _ = Test.objects.get_or_create(year = test_year)
            for title, answer in content['answers'].items():
                Task.objects.create(topic=topic, title=title, score=task_score, correct_answer = answer, test = test)
                
    except Exception as e:
            raise RuntimeError(f"Error during processing: {str(e)}")
            
                    

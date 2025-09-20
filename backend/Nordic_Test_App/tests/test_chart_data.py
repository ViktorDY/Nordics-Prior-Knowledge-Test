
from django.test import TestCase
from django.db.models import Sum
from Nordic_Test_App.utils.chart_data import *
from Nordic_Test_App.model_factories import *
import numpy as np


class GeneralResultsChartDataTest(TestCase):
    BIN_COUNT = 5

    def setUp(self):
        # Create common data used in multiple tests
        self.tasks = TaskFactory.create_batch(5, score=10)  # Each task has a max score of 10
        self.students = StudentFactory.create_batch(10)  # Create 10 students
        for student in self.students:
            for task in self.tasks:
                ScoreFactory(student=student, topic=task.topic, score=np.random.randint(0, 10))  # Random scores for each task
    
    def test_no_scores(self):
        x, y = get_general_results_chart_data(scores=Score.objects.none(), bin_count=self.BIN_COUNT, tasks=Task.objects.all())
        self.assertEqual(list(x), [])
        self.assertEqual(list(y), [])

    def test_no_tasks(self):
        x, y = get_general_results_chart_data(scores=Score.objects.all(), bin_count=self.BIN_COUNT, tasks=Task.objects.none())
        self.assertEqual(list(x), [])
        self.assertEqual(list(y), [])

    def test_scores_full_range(self):
        for i, student in enumerate(self.students):
            ScoreFactory(student=student, score=i % 10, topic=self.tasks[0].topic)  # Scores in range [0, 100]
        
        x, y = get_general_results_chart_data(scores=Score.objects.all(), bin_count=self.BIN_COUNT, tasks=Task.objects.all())
        self.assertEqual(len(x), self.BIN_COUNT)  # Ensure correct number of bins
        self.assertTrue(all(0 <= val <= 100 for val in x))  # Check bin ranges
        self.assertTrue(sum(y) <= 100) 
    
    def test_single_bin(self):
        
        
        x, y = get_general_results_chart_data(scores=Score.objects.all(), bin_count=1, tasks=Task.objects.all())
        self.assertEqual(len(x), 1)
        self.assertEqual(sum(y), 100) 


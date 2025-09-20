from django.test import TestCase
from Nordic_Test_App.model_factories import *
from Nordic_Test_App.utils.helper_functions import *
from statistics import mean

'''Testing with help of ChatGPT'''




class CoursesToExcludeTestCase(TestCase):
    
    def test_courses_to_exclude_with_valid_input(self):
        courses = ["Math 101", "Math 201", "Math 301", "Math 401"]
        
        # Call the function with "Math 201"
        result = courses_to_exclude("Math 201", courses)

        # Validate the result: it should exclude "Math 101" and return the courses with higher index
        self.assertEqual(result, ["Math 301", "Math 401"])

    def test_courses_to_exclude_with_first_course(self):
        courses = ["Math 101", "Math 201", "Math 301", "Math 401"]
        
        # Call the function with the first course "Math 101"
        result = courses_to_exclude("Math 101", courses)

        # Validate the result: it should exclude "Math 101" and return the remaining courses
        self.assertEqual(result, ["Math 201", "Math 301", "Math 401"])

    def test_courses_to_exclude_with_last_course(self):
        courses = ["Math 101", "Math 201", "Math 301", "Math 401"]
        
        # Call the function with the last course "Math 401"
        result = courses_to_exclude("Math 401", courses)

        # Validate the result: no courses should be returned because "Math 401" is the last course
        self.assertEqual(result, [])

    def test_courses_to_exclude_with_non_existent_course(self):
        courses = ["Math 101", "Math 201", "Math 301", "Math 401"]
        
        # Call the function with a non-existent course "Math 999"
        result = courses_to_exclude("Math 999", courses)

        # Validate the result: if the course doesn't exist, it should return an empty list
        self.assertEqual(result, [])

class UtilsTestCase(TestCase):
    def setUp(self):
        # Create a Test and associated data
        self.test = TestFactory(year=2024)
        self.topic_math = TopicFactory(name="Math")
        self.topic_science = TopicFactory(name="Science")
        
        # Create Tasks for each topic
        TaskFactory(topic=self.topic_math, test=self.test, score=10)
        TaskFactory(topic=self.topic_math, test=self.test, score=5)
        
        TaskFactory(topic=self.topic_science, test=self.test, score=15)
        TaskFactory(topic=self.topic_science, test=self.test, score=5)
        
        # Create Students and their Scores
        self.student1 = StudentFactory()
        self.student2 = StudentFactory()
        
        ScoreFactory(student=self.student1, topic=self.topic_math, score=7)
        ScoreFactory(student=self.student2, topic=self.topic_math, score=8)
        ScoreFactory(student=self.student1, topic=self.topic_science, score=12)
        ScoreFactory(student=self.student2, topic=self.topic_science, score=10)
    
    def test_get_mean_score(self):
        # Fetch Scores and Tasks
        scores = ScoreFactory._meta.model.objects.all()
        tasks = TaskFactory._meta.model.objects.all()
        
        # Call the function
        mean_score = get_mean_score(scores=scores, tasks=tasks)
        
        expected_mean_score = round(52.86, 1)
        self.assertEqual(mean_score, expected_mean_score)
    
    def test_get_topic_max_score(self):
        tasks = TaskFactory._meta.model.objects.all()
        
        # Call the function for each topic
        math_max_score = get_topic_max_score(tasks=tasks, topic_name="Math")
        science_max_score = get_topic_max_score(tasks=tasks, topic_name="Science")
        
        # Verify the calculations
        self.assertEqual(math_max_score, 15)
        self.assertEqual(science_max_score, 20)
    
    def test_get_num_students(self):
        scores = ScoreFactory._meta.model.objects.all()
        
        # Call the function
        num_students = get_num_students(scores=scores)
        
        # Verify the count
        self.assertEqual(num_students, 2)
    
    def test_get_test_max_score(self):
        tasks = TaskFactory._meta.model.objects.all()
        
        # Call the function
        test_max_score = get_test_max_score(tasks=tasks)
    
        self.assertEqual(test_max_score, 35)

    def test_get_mean_score_no_scores(self):
        """Test mean score calculation when no scores exist."""
        scores = ScoreFactory._meta.model.objects.none()
        tasks = TaskFactory._meta.model.objects.all()
        
        mean_score = get_mean_score(scores=scores, tasks=tasks)
        self.assertEqual(mean_score, 0, "Mean score should be 0 if no scores exist.")
    
    def test_get_mean_score_no_tasks(self):
        """Test mean score calculation when no tasks exist."""
        scores = ScoreFactory._meta.model.objects.all()
        tasks = TaskFactory._meta.model.objects.none()
        
        mean_score = get_mean_score(scores=scores, tasks=tasks)
        self.assertEqual(mean_score, 0, "Mean score should be 0 if no tasks exist.")
    
    def test_get_topic_max_score_no_tasks(self):
        """Test topic max score calculation when no tasks exist."""
        tasks = TaskFactory._meta.model.objects.none()
        
        topic_max_score = get_topic_max_score(tasks=tasks, topic_name="Math")
        self.assertIsNone(topic_max_score, "Topic max score should be None if no tasks exist.")
    
    def test_get_topic_max_score_nonexistent_topic(self):
        """Test topic max score for a topic that doesn't exist."""
        tasks = TaskFactory._meta.model.objects.all()
        
        topic_max_score = get_topic_max_score(tasks=tasks, topic_name="Nonexistent Topic")
        self.assertIsNone(topic_max_score, "Topic max score should be None for a nonexistent topic.")
    
    def test_get_num_students_no_scores(self):
        """Test number of students when no scores exist."""
        scores = ScoreFactory._meta.model.objects.none()
        
        num_students = get_num_students(scores=scores)
        self.assertEqual(num_students, 0, "Number of students should be 0 if no scores exist.")
    
    def test_get_test_max_score_no_tasks(self):
        """Test test max score when no tasks exist."""
        tasks = TaskFactory._meta.model.objects.none()
        
        test_max_score = get_test_max_score(tasks=tasks)
        self.assertIsNone(test_max_score, "Test max score should be None if no tasks exist.")
    
class GetTopicCorrectnessRateTestCase(TestCase):
    def setUp(self):
        # Create a Test instance
        self.test = TestFactory(year=2024)
        
        # Create Topics
        self.topic_math = TopicFactory(name="Math")
        self.topic_science = TopicFactory(name="Science")
        
        # Create Tasks for each topic
        TaskFactory(topic=self.topic_math, test=self.test, score=10)
        TaskFactory(topic=self.topic_math, test=self.test, score=5)
        
        TaskFactory(topic=self.topic_science, test=self.test, score=15)
        TaskFactory(topic=self.topic_science, test=self.test, score=5)
        
        # Create Students and their Scores
        self.student1 = StudentFactory()
        self.student2 = StudentFactory()
        
        ScoreFactory(student=self.student1, topic=self.topic_math, score=7)
        ScoreFactory(student=self.student2, topic=self.topic_math, score=8)
        ScoreFactory(student=self.student1, topic=self.topic_science, score=12)
        ScoreFactory(student=self.student2, topic=self.topic_science, score=10)

    def test_topic_correctness_rate_math(self):
        # Fetch the data
        scores = Score.objects.all()
        tasks = Task.objects.all()

        # Calculate correctness rate for Math
        correctness_rate = get_topic_correctness_rate(topic_name="Math", scores=scores, tasks=tasks)

        # Calculate expected value
        topic_max_score = 10 + 5  # Total possible score for Math
        mean_score = (7 + 8) / 2  # Average score for Math
        expected_rate = round((mean_score / topic_max_score) * 100, 2)

        # Assert correctness
        self.assertEqual(correctness_rate, expected_rate)

    def test_topic_correctness_rate_science(self):
        # Fetch the data
        scores = Score.objects.all()
        tasks = Task.objects.all()

        # Calculate correctness rate for Science
        correctness_rate = round(get_topic_correctness_rate(topic_name="Science", scores=scores, tasks=tasks),2)

        # Calculate expected value
        topic_max_score = 15 + 5  # Total possible score for Science
        mean_score = (12 + 10) / 2  # Average score for Science
        expected_rate = round((mean_score / topic_max_score) * 100, 2)

        # Assert correctness
        self.assertEqual(correctness_rate, expected_rate)

    def test_topic_with_no_scores(self):
        # Fetch the data but do not create scores
        scores = Score.objects.none()
        tasks = Task.objects.all()

        # Calculate correctness rate for a topic with no scores
        correctness_rate = get_topic_correctness_rate(topic_name="Math", scores=scores, tasks=tasks)

        # Assert correctness rate is 0
        self.assertEqual(correctness_rate, 0)

    def test_topic_with_no_tasks(self):
        # Fetch the data but do not create tasks
        scores = Score.objects.all()
        tasks = Task.objects.none()

        # Calculate correctness rate for a topic with no tasks
        correctness_rate = get_topic_correctness_rate(topic_name="Math", scores=scores, tasks=tasks)

        # Assert correctness rate is 0
        self.assertEqual(correctness_rate, 0)
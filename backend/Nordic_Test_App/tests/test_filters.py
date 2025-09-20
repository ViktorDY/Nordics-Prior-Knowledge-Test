from django.test import TestCase
from Nordic_Test_App.models import *
from Nordic_Test_App.utils.filters import *
from Nordic_Test_App.model_factories import *
from Nordic_Test_App.utils.form_constants import *

"""Testing with help of ChatGPT"""



class ScoreFilterSetTestCase(TestCase):
    def setUp(self):
        # Create course types and courses
        elective_type = CourseTypeFactory(name="elective")
        math_type = CourseTypeFactory(name="math")
        
        elective_course1 = CourseFactory(name="Art", type=elective_type)
        elective_course2 = CourseFactory(name="Music", type=elective_type)
        math_course = CourseFactory(name="Algebra", type=math_type)

        test_2023 = TestFactory(year = '2023')
        test_2024 = TestFactory(year = '2024')
        
        # Create an institution
        institution = InstitutionFactory(name="Test University", country="Norway")
        institution_2 = InstitutionFactory(name="Test University 2", country="Sweden")
        # Create students with different configurations
        self.student1 = StudentFactory(
            institution=institution,
            graduate_year="2024",
            courses=[elective_course1, math_course],
            test = test_2023
            
        )
        self.student2 = StudentFactory(
            institution=institution,
            graduate_year="2025",
            courses=[math_course],
            test = test_2024
        )
        self.student3 = StudentFactory(
            institution=institution_2,
            graduate_year="2023",
            courses=[elective_course2],
            test = test_2024
            
        )
        
        # Create scores
        self.score1 = ScoreFactory(student=self.student1, score=85)
        self.score2 = ScoreFactory(student=self.student2, score=90)
        self.score3 = ScoreFactory(student=self.student3, score=70)

    def test_filter_by_institution(self):
        institution = "Test University"
        queryset = Score.objects.all()
        filtered_queryset = ScoreFilterSet().filter_institution(
        queryset=queryset,
        name="institution_filter",
        institution=institution
    )
        self.assertEqual(filtered_queryset.count(), 2)

    def test_filter_by_graduate_year(self):
        queryset = Score.objects.all()
        graduate_year = '2024'
        filtered_queryset = ScoreFilterSet().filter_graduate_year(
            queryset=queryset,
            name='graduate_year_filter', 
            graduate_year=graduate_year
        )


        self.assertEqual(filtered_queryset.count(), 1)
        self.assertEqual(filtered_queryset.first(), self.score1)

    def test_filter_by_country(self):
        country = 'Norway'
        queryset = Score.objects.all()
        filtered_queryset = ScoreFilterSet().filter_country(
            queryset=queryset,
            name='country_filter', 
            country=country
        )
        self.assertEqual(filtered_queryset.count(), 2)

    def test_filter_by_electives(self):
        electives =  ["Art"]
        queryset = Score.objects.all()
        filtered_queryset = ScoreFilterSet().filter_electives(
            queryset=queryset,
            name='electives_filter', 
            electives = electives
        )
        self.assertEqual(filtered_queryset.count(), 1)
        self.assertEqual(filtered_queryset.first(), self.score1)

    def test_exclude_students_with_electives(self):
        electives = [NO_ELECTIVE_OPTION]
        queryset = Score.objects.all()
        filtered_queryset = ScoreFilterSet().filter_electives(
            queryset=queryset,
            name='electives_filter', 
            electives = electives
        )
        self.assertEqual(filtered_queryset.count(), 1)
        self.assertTrue(filtered_queryset.filter(id=self.student2.id).exists())

    def test_filter_by_math_course(self):
        math_course = "Algebra"
        queryset = Score.objects.all()
        
        filtered_queryset = ScoreFilterSet().filter_math_course(
            queryset=queryset,
            name='math_course_filter', 
            math_course=math_course
        )


        self.assertEqual(filtered_queryset.count(), 2)
        self.assertTrue(filtered_queryset.filter(id=self.student2.id).exists())
        self.assertTrue(filtered_queryset.filter(id=self.student1.id).exists())

    def test_filter_by_test_year(self):
        year = '2024'
        queryset = Score.objects.all()
        filtered_queryset = ScoreFilterSet().filter_test_year(
            queryset=queryset,
            name='year_filter', 
            year = year
        )
        self.assertEqual(filtered_queryset.count(), 2)
        self.assertTrue(filtered_queryset.filter(id=self.student2.id).exists())
        self.assertTrue(filtered_queryset.filter(id=self.student3.id).exists())
        
    
    def test_get_filtered_queryset_every_test_year_option(self):
        # Test filter with EVERY_TEST_YEAR_OPTION to ensure it returns all scores
        year = EVERY_TEST_YEAR_OPTION
        queryset = Score.objects.all()
        filtered_queryset = ScoreFilterSet().filter_test_year(
            queryset=queryset,
            name='year_filter', 
            year = year
        )

        # Verify that all scores are returned, regardless of the year
        self.assertEqual(filtered_queryset.count(), 3)
        self.assertIn(self.score1, filtered_queryset)
        self.assertIn(self.score2, filtered_queryset)
        self.assertIn(self.score3, filtered_queryset)




class TestFilter_form_options_which_meets_threshold(TestCase):
    
    def setUp(self):

        self.country = 'Norway'
        self.year = '2024'
        self.queryset = Score.objects.all()
        self.test = Test.objects.create(year = self.year)
        self.institution = Institution.objects.create(name = 'inst1', country = self.country)
        self.topic = Topic.objects.create(name = "test_topic")
        self.task = Task.objects.create(score = 1, topic = self.topic, title = 'test_task', correct_answer = "test",test = self.test)
        
        elective_type = CourseType.objects.create(name = 'elective')

        self.elective1 = Course.objects.create(name='elective1', type = elective_type)
        self.elective2 = Course.objects.create(name='elective2', type = elective_type)
      
        # some mock students
        self.student1 = Student.objects.create(test = self.test, institution = self.institution, university_experience = False)
        self.student2 = Student.objects.create(test = self.test, institution = self.institution, university_experience = False)
        self.student3 = Student.objects.create(test = self.test, institution = self.institution, university_experience = False)

        #student with 2 electives
        self.student1.courses.add(self.elective1)
        #student with 1 elective
        self.student1.courses.add(self.elective2)
        # student without elective
        self.student2.courses.add(self.elective1)
        

        Score.objects.create(student = self.student1, topic = self.topic, score = 1)
        Score.objects.create(student = self.student2, topic = self.topic, score = 1)
        Score.objects.create(student = self.student3, topic = self.topic, score = 1)
       
    def test_min_queryset_length_one(self):

        min_queryset_length = 1
        filtered_options = filter_form_options_which_meets_threshold(
            year = self.year,
            country = self.country,
            form_options={'electives':[self.elective1.name,self.elective2.name]},
            default_queryset=Score.objects.all(),
            minimum_queryset_length=min_queryset_length
        )


        self.assertTrue(self.elective1.name in filtered_options['electives'])
        self.assertFalse(self.elective2.name in filtered_options['electives'])
   

    def test_min_queryset_length_two(self):

        min_queryset_length = 2
        filtered_options = filter_form_options_which_meets_threshold(
            year = self.year,
            country = self.country,
            form_options={'electives':[self.elective1.name,self.elective2.name]},
            default_queryset=Score.objects.all(),
            minimum_queryset_length=min_queryset_length
        )

        

        self.assertFalse(self.elective1.name in filtered_options['electives'])
        self.assertFalse(self.elective2.name in filtered_options['electives'])
    
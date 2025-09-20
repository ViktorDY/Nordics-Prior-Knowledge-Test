import factory
from Nordic_Test_App.models import *
from factory.django import DjangoModelFactory

"""Used for testing"""

class TestFactory(DjangoModelFactory):
    class Meta:
        model = Test
    year = 2024

class CourseTypeFactory(DjangoModelFactory):
    class Meta:
        model = CourseType
    name = "test type"

class CourseFactory(DjangoModelFactory):
    class Meta:
        model = Course
    name = "test course"
    type = factory.SubFactory(CourseTypeFactory)

class InstitutionFactory(DjangoModelFactory):

    class Meta:
        model = Institution
    name = 'test institution'
    country = 'test country'

class StudentFactory(DjangoModelFactory):
    class Meta:
        model = Student

    institution = factory.SubFactory(InstitutionFactory)
    graduate_year = '2024'
    university_experience = False
    outside_experience = False
    test = factory.SubFactory(TestFactory)
    
    @factory.post_generation
    def courses(self, create, extracted, **kwargs):
        if not create:
            return
        if extracted:
            # If courses were passed in during the factory call, add them
            for course in extracted:
                self.courses.add(course)
        else:
            # Create and add default courses if none were provided
            courses = [
                CourseFactory(name = "course 1"),
                CourseFactory(name = "course 2"),
                CourseFactory(name = "course 3")
            ]
             
            self.courses.add(*courses)

class TopicFactory(DjangoModelFactory):
    class Meta:
        model = Topic
    name = 'test topic'

class ScoreFactory(DjangoModelFactory):
    class Meta:
        model = Score
    student = factory.SubFactory(StudentFactory)
    topic = factory.SubFactory(TopicFactory)
    score = 1

class TaskFactory(DjangoModelFactory):
    class Meta:
        model = Task
    title = 'test task'
    topic = factory.SubFactory(TopicFactory)
    score = 10
    correct_answer = 'test answer'
    test = factory.SubFactory(TestFactory)
    
    

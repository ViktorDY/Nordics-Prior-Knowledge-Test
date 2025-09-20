from Nordic_Test_App.models import *
import pandas as pd

from database_import import *
from database_import.database_to_csv_mapper import StudentTableMapper

class CSVDataImporter:
    """
    Responsible for importing CSV data into the database.

    This class facilitates adding data from a CSV file to the database.
    It handles preprocessing, adding institutions, courses, and course types, 
    and creating student-related records such as submissions and answers.

    Note:
        This is based on the csv format of norway_clean_2024.csv

    Attributes:
        csv_file (str): Path to the CSV file to be processed.
        country (str): The country associated with the data being processed.
        test_year (int): The year of the test associated with the data.
        df (DataFrame): The loaded DataFrame from the provided CSV file.
        mapper (StudentTableMapper): A mapper instance to translate CSV columns to database fields.
    """

    def __init__(self, csv_file_path:str, test_year:int,delimiter:str, country:str, mapper:StudentTableMapper):
        self.csv_file = csv_file_path
        self.country = country
        self.test_year = test_year
        self.df = pd.read_csv(csv_file_path, delimiter = delimiter)
        self.mapper = mapper


    
    def get_df(self):
        return self.df
    
    def add_course_types(self, course_types:list):
        """Add new course types to database (math, elective, etc)
            If they already exist, then it doesn't add them
        """
        for type in course_types:
            if not CourseType.objects.filter(name = type).exists():
                CourseType.objects.create(name = type)
            else:
                print(f'{type}  already exists in the CourseType table')

        print("Coursetypes added sucessfully")

    def add_institutions(self, institutions):
        """Add new institution to database 
            If they already exist, then it doesn't add them
        """
        institution_to_add = []
        if not institutions:
            raise ValueError("Cannot find any institutitons")
    
        for institution in institutions:
            if not Institution.objects.filter(name=institution, country=self.country).exists():
                Institution.objects.create(name=institution, country=self.country)
                institution_to_add.append(institution)
            else:
                print(f'{institution} already exists in the Institution table')

        print(f"{institution_to_add} were added to institutions table")
  

    def add_courses(self,courses, course_type):
        course_to_add = []
        for course in courses:
            if not Course.objects.filter(name = course).exists():
                Course.objects.create(name = course, country = self.country, type = CourseType.objects.get(name = course_type))
                course_to_add.append(course)
            else:
                print(f'{course} already exists in the Course table')
        print(f"{course_to_add} were added to Course table")


    

    def create_student(self,row):
        """Helper function to prepare a Student instance.""" 
       

        graduate_year = row[self.mapper.graduate_year] if pd.notna(row[self.mapper.graduate_year]) else None
        difficulty = row[self.mapper.difficulty] if pd.notna(row[self.mapper.difficulty]) else None
        outside_experience = (row[self.mapper.outside_experience] == 'yes') if pd.notna(row[self.mapper.outside_experience]) else None
        university_experience = (row[self.mapper.university_experience] != 'no') if pd.notna(row[self.mapper.university_experience]) else None
        institution = (Institution.objects.get(name = row[self.mapper.institution])) if pd.notna(row[self.mapper.institution]) else None
        test, _ = Test.objects.get_or_create(year=self.test_year)

        return Student(
            institution=institution,
            graduate_year=graduate_year,
            outside_experience=outside_experience,
            university_experience=university_experience,
            difficulty = difficulty,
            test=test
        )
        

    def get_answers(self,student,row):
        """Helper function to prepare a list of StudentAnswer instances."""
        answers = []
        for task in Task.objects.all():
            title = task.title
            answer = row.get(title)
            answers.append(StudentAnswer(student = student, task = task, answer = answer))
        return answers

    def add_courses_to_student(self,student,row):
        """Helper function to add courses to a student."""
        for course in Course.objects.filter(country = self.country):
            column_name = ""
            if course.type.name == 'elective':
                column_name +=('ElectiveCourse.' + course.name)
            elif course.type.name == 'math':
                column_name +=('MathCourse.' + course.name)
            if pd.notna(row[column_name]):
                student.courses.add(course)
            


    def add_student_submissions(self):
        """ Adds students to Student model,
            adds their courses to the Courses model
            adds their answer to StudentAnswer model, 
            and grades submissions to the Score model"""
        
       
        try:
            students = []
            student_answers = []

            # First loop: creating students
            for _, row in self.df.iterrows():
                students.append(self.create_student(row))

            created_students = Student.objects.bulk_create(students)
            print('Students added: ',len(created_students))

            # Second loop: associating student answers and courses
            for student, row in zip(created_students, self.df.iterrows()):
                row = row[1]
                student_answers.extend(self.get_answers(student, row))
                self.add_courses_to_student(student, row)

            # Bulk create student answers
            print('Adding student answers...')
            StudentAnswer.objects.bulk_create(student_answers)
            print("Answers added.")
    


        except Exception as e:
            raise RuntimeError(f"Error during processing: {str(e)}")
        return created_students
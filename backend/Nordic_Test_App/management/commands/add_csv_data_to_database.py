
from django.core.management.base import BaseCommand
from Nordic_Test_App.models import Institution
import pandas as pd

from typing import Any
import os
from database_import.grade_submissions import grade_answers
from database_import.CSVDataImporter import *

from database_import.database_to_csv_mapper import *


"""The command for adding csv data to the database
    """

class Command(BaseCommand):
    help = 'Add submission info from csv file to database'
    

    def handle(self, *args: Any, **options: Any) -> str | None:
    

        mapper = StudentTableMapper(
            institution= 'Institution',
            graduate_year='GraduateYear',
            difficulty='difficulty',
            outside_experience='OutsideExperience',
            university_experience='UniversityExperience'
        )


        # Norway 2024

        csv_file_path = 'data/test_2024/Norway/norway_clean_2024.csv'
        country = "Norway"
        test_year = 2024

        importer = CSVDataImporter(
            test_year=test_year,
            csv_file_path = csv_file_path, 
            delimiter = ";", 
            country = country, 
            mapper=mapper)


        df = importer.get_df()

        # add static data if needed
        course_types = ['math', 'elective']  # the course types are hardcoded for now 
        
        institutions = list(df['Institution'].dropna().unique())
        math_courses =  [column.split('MathCourse.')[1] for column in df.columns if 'MathCourse' in column]
        elective_courses = [column.split('ElectiveCourse.')[1] for column in df.columns if 'ElectiveCourse' in column]

        importer.add_course_types(course_types)
        importer.add_courses(courses=math_courses, course_type='math')
        importer.add_courses(courses = elective_courses, course_type='elective')
        importer.add_institutions(institutions)


        students = importer.add_student_submissions()

        grade_answers(students)



        # Sweden 2024


        csv_file_path = 'data/test_2024/Sweden/sweden_clean_2024.csv'
        grading_condition = lambda answer: answer.startswith('o ')
        country = "Sweden"
        test_year = 2024

        importer = CSVDataImporter(
            test_year=test_year,
            csv_file_path = csv_file_path, 
            delimiter = ";", 
            country = country, 
            mapper=mapper)


        df = importer.get_df()

       
        
        institutions = list(df['Institution'].dropna().unique())
        math_courses =  [column.split('MathCourse.')[1] for column in df.columns if 'MathCourse' in column]
        elective_courses = [column.split('ElectiveCourse.')[1] for column in df.columns if 'ElectiveCourse' in column]

        importer.add_course_types(course_types)
        importer.add_courses(courses=math_courses, course_type='math')
        importer.add_courses(courses = elective_courses, course_type='elective')
        importer.add_institutions(institutions)


        students = importer.add_student_submissions()

        grade_answers(students, pre_graded=True, grading_condition=grading_condition)

       
        self.stdout.write(self.style.SUCCESS(f'Successfully added data.'))

        
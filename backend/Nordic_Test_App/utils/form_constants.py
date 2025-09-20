from Nordic_Test_App.models import *
from django.db.models import IntegerField
from django.db.models.functions import Cast
from datetime import datetime


MATH_COURSES_FOR_FORM = {
    'Norway':['2P','S2','R1','R2'],
    'Sweden':['3c','4','5']

} 
RANKED_MATH_COURSES = {
    'Norway': ['1P','1T', '2P', 'S1','S2', 'R1', 'R2'],
    'Sweden': [ '1c','2c','3c','4','5']
}

YEAR_2023_AND_FORWARD_OPTION = '2023 and forward'


EVERY_TEST_YEAR_OPTION = 'all test years'
NO_ELECTIVE_OPTION = 'None'

ALL_COUNTRIES_LABEL = 'all countries'
MINIMUM_QUERYSET_LENGTH = 15

RANKED_MATH_COURSES = {
    'Norway': ['1P','1T', '2P', 'S1','S2', 'R1', 'R2'],
    'Sweden': [ '1c','2c','3c','4','5']
}


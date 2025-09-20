from django.test import TestCase

from Nordic_Test_App.model_factories import *
from Nordic_Test_App.utils.form_constants import *
from Nordic_Test_App.models import *
from rest_framework.test import APIClient
from django.urls import reverse
import pytest

class GeneralResultsViewTest(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.url = reverse('general_results')


    def test_general_results_no_students(self):
        response = self.client.get(self.url, data={})
        # Assert that the response status code is 200 (OK)
        self.assertEqual(response.status_code, 200)
        
        # Assert that the response contains 'chart_data' and 'stats'
        self.assertIn('error_message', response.data)



    def test_general_results_valid_content(self):           
        ScoreFactory.create_batch(MINIMUM_QUERYSET_LENGTH)

        response = self.client.get(self.url, data={})
       
        self.assertEqual(response.status_code, 200)
    
        self.assertIn('chart_data', response.data)
        self.assertIn('stats', response.data)

    def test_general_results_below_minimum_queryset(self):
        """Test when the number of students is below MINIMUM_QUERYSET_LENGTH."""
        ScoreFactory.create_batch(MINIMUM_QUERYSET_LENGTH - 1)
        response = self.client.get(self.url, data={})
        self.assertEqual(response.status_code, 200)
        self.assertIn('error_message', response.data)

    
       

        

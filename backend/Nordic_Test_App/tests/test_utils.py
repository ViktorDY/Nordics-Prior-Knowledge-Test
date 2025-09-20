from django.test import SimpleTestCase

from django.test import TestCase
from unittest.mock import MagicMock, patch
from django.db.models import Sum

from database_import.grade_submissions import is_correct_answer


class IsCorrectAnswerTestCase(TestCase):
    
    def test_correct_string_answers(self):
        # Test string answers with varying case and whitespaces
        self.assertTrue(is_correct_answer("Answer", " answer "))
        self.assertTrue(is_correct_answer("answer", "ANSWER"))
        self.assertTrue(is_correct_answer("correct", "CORRECT"))
        
    def test_incorrect_string_answers(self):
        # Test incorrect string answers
        self.assertFalse(is_correct_answer("answer1", "answer2"))
        self.assertFalse(is_correct_answer("answer", "wrong answer"))
        
    def test_correct_numeric_answers(self):
        # Test numeric answers, including integer and float comparisons
        self.assertTrue(is_correct_answer("24", "24.0"))
        self.assertTrue(is_correct_answer(" 10 ", "10"))
        self.assertTrue(is_correct_answer(12, 12.0))
    
    def test_incorrect_numeric_answers(self):
        # Test incorrect numeric answers
        self.assertFalse(is_correct_answer("10", "11"))
        self.assertFalse(is_correct_answer(5, 6.0))
    
    def test_mixed_type_answers(self):
        # Test comparison between strings and numbers
        self.assertTrue(is_correct_answer("24", 24))
        self.assertFalse(is_correct_answer("24", 25))
    
    def test_empty_or_invalid_answers(self):
        # Test cases with invalid inputs
        self.assertFalse(is_correct_answer("", "answer"))
        self.assertFalse(is_correct_answer(None, "answer"))
        self.assertTrue(is_correct_answer("", ""))  # both empty should return True
        self.assertTrue(is_correct_answer(None, None))  # both None should return True
    

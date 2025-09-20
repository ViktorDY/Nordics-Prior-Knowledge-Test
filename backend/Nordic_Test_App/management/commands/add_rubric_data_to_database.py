from django.core.management.base import BaseCommand
from Nordic_Test_App.models import Institution
import pandas as pd
from database_import import task_import
from typing import Any
import os
import json

class Command(BaseCommand):
    help = 'Add task data from json file to database'

    

    def handle(self, *args: Any, **options: Any) -> str | None:
        file_path = 'data/test_2024/rubric2024.json'
        test_year = 2024
        with open(file_path, 'r') as file:
            data = json.load(file)

        task_import.add_tasks_from_json(data = data, test_year = test_year)
        
        self.stdout.write(self.style.SUCCESS(f'Successfully added data from {file_path}'))

        
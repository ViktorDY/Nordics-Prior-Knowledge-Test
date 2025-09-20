import pandas as pd
import json
import numpy as np
import os


'''Goal: create a csv with same format as norway_clean_2024'''

current_dir = os.path.dirname(__file__)


filename = os.path.join(current_dir, 'sweden_raw_2024.ods')
df = pd.read_excel(filename,engine='odf')

df['UniversityExperience'] = df['uni_course'].apply(lambda x: 'no' if x == 'no' else 'yes')
df['Institution'] = "Linköping University"
df = df.drop(df.filter(regex='booltext').columns, axis=1)

# handling task names, want to match with rubric
task_columns = [
    list(df.filter(regex = 'types').columns),
    list(df.filter(regex = 'operators').columns),
    list(df.filter(regex = 'variables').columns),
    list(df.filter(regex = 'bool').columns),
    list(df.filter(regex = 'cond').columns),
    list(df.filter(regex = 'loops').columns),
    list(df.filter(regex = 'lists').columns),
    list(df.filter(regex = 'functions').columns)
]
with open('../rubric2024.json', 'r') as file:
        rubric = json.load(file)



for old_column_names, topic in zip(task_columns, list(rubric.keys())):
        new_column_names =  list(rubric[topic]['answers'].keys())
        renames_dict =  dict(zip(old_column_names, new_column_names))
        df = df.rename(columns=renames_dict)

# adding relevant math and elective courses
df['MathCourse.1c'] = np.where(df['math_courses'].str.contains('1c', case=False, na=False), 1, np.nan)
df['MathCourse.2c'] = np.where(df['math_courses'].str.contains('2c', case=False, na=False), 1, np.nan)
df['MathCourse.3c'] = np.where(df['math_courses'].str.contains('3c', case=False, na=False), 1, np.nan)
df['MathCourse.4'] = np.where(df['math_courses'].str.contains('4', case=False, na=False), 1, np.nan)
df['MathCourse.5'] = np.where(df['math_courses'].str.contains('5', case=False, na=False), 1, np.nan)

df['ElectiveCourse.Prog1'] = np.where(df['prog_courses'].str.contains('prog1', case=False, na=False), 1, np.nan)
df['ElectiveCourse.Prog2'] = np.where(df['prog_courses'].str.contains('prog2', case=False, na=False), 1, np.nan)
df['ElectiveCourse.Web1'] = np.where(df['prog_courses'].str.contains('web1', case=False, na=False), 1, np.nan)
df['ElectiveCourse.Web2'] = np.where(df['prog_courses'].str.contains('web2', case=False, na=False), 1, np.nan)




# handle graduate year
df = df.rename(columns={'prev_done':'GraduateYear'})
df['GraduateYear'] = pd.to_numeric(df['GraduateYear'], errors='coerce')
df['GraduateYear'] = df['GraduateYear'].apply(lambda x: 'Before 2023' if x < 2023 else int(x) if not pd.isna(x) else x)

# adding binary outside experience column
df['OutsideExperience'] = df['other_experience'].apply(lambda x: "no" if x == 'none'  else "yes" )


# adding learned python column

df['LearnedPython'] = df['math_python'].apply(lambda x: "yes" if x == "yes" else "no" )

# handling difficulty
dif_dict = {
    -3:'Very easy',
    -2: 'Easy',
    -1: 'Slightly easy',
    0: 'Neutral',
    1: 'Slightly hard',
    2: 'Hard',
    3: 'Very hard'
    }
df['difficulty'] = df['difficulty'].replace(dif_dict)

# dropping irrelevant columns
df = df.drop( columns=['Group', 'gender', 'uni_course', 'instructions', 'other_experience', 'math_courses','prog_courses', 'math_python'])

new_filename = os.path.join(current_dir, 'sweden_clean_2024.csv')

df.to_csv(new_filename, encoding="utf8", sep=";")

        

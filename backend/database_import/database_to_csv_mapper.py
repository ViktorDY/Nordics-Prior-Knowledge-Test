from dataclasses import dataclass

@dataclass
class StudentTableMapper:
    """Maps CSV column  names to database model fields."""
    institution: str
    graduate_year: str
    difficulty: str
    outside_experience: str
    university_experience: str



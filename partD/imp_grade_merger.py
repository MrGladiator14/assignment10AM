from collections import defaultdict
from typing import Dict, List, Literal, Optional, Union

def merge_student_grades(
    semester1: Dict[str, Union[float, int]], 
    semester2: Dict[str, Union[float, int]]
) -> Dict[str, Union[float, str, List[str]]]:
    """
    Merge two dictionaries of student grades and analyze academic performance.
    
    Args:
        semester1: Subject -> grade mapping for first semester
        semester2: Subject -> grade mapping for second semester
        
    Returns:
        Dictionary with:
        - combined_gpa: Overall GPA across all subjects
        - grade_trend: 'improving', 'declining', 'stable', or 'insufficient_data'
        - common_subjects: List of subjects taken in both semesters
        
    Raises:
        ValueError: If both input dictionaries are empty
    """
    if not semester1 and not semester2:
        raise ValueError("At least one semester must have grades")
    
    all_grades = defaultdict(list)
    
    for subject, grade in semester1.items():
        if not isinstance(grade, (int, float)) or grade < 0 or grade > 4:
            raise ValueError(f"Invalid grade {grade} for subject {subject}")
        all_grades[subject].append(float(grade))
    
    for subject, grade in semester2.items():
        if not isinstance(grade, (int, float)) or grade < 0 or grade > 4:
            raise ValueError(f"Invalid grade {grade} for subject {subject}")
        all_grades[subject].append(float(grade))
    
    subject_averages = {
        subject: sum(grades) / len(grades) 
        for subject, grades in all_grades.items()
    }
    combined_gpa = sum(subject_averages.values()) / len(subject_averages)
    
    common_subjects = sorted(set(semester1.keys()) & set(semester2.keys()))
    
    trend: Literal["improving", "declining", "stable", "insufficient_data"]
    if not common_subjects:
        trend = "insufficient_data"
    else:
        try:
            semester1_avg = sum(semester1[subject] for subject in common_subjects) / len(common_subjects)
            semester2_avg = sum(semester2[subject] for subject in common_subjects) / len(common_subjects)
            
            diff = semester2_avg - semester1_avg
            if diff > 0:
                trend = "improving"
            elif diff < 0:
                trend = "declining"
            else:
                trend = "stable"
        except KeyError:
            trend = "insufficient_data"
    
    return {
        "combined_gpa": round(combined_gpa, 3),
        "grade_trend": trend,
        "common_subjects": common_subjects
    }

if __name__ == "__main__":
    semester1 = {"Math": 3.7, "Physics": 3.3, "Chemistry": 3.5, "Biology": 3.8}
    semester2 = {"Math": 3.9, "Physics": 3.1, "History": 3.6, "Literature": 3.4}
    
    result = merge_student_grades(semester1, semester2)
    print(result)

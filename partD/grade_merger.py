from collections import defaultdict
from typing import Dict, Tuple, List

def merge_student_grades(semester1: Dict[str, float], semester2: Dict[str, float]) -> Dict[str, object]:
    """
    Merge two dictionaries of student grades and analyze the combined data.
    
    Args:
        semester1: Dictionary of subject -> grade for first semester
        semester2: Dictionary of subject -> grade for second semester
    
    Returns:
        Dictionary containing combined GPA, grade trend, and common subjects
    """
    all_grades = defaultdict(list)
    
    for subject, grade in semester1.items():
        all_grades[subject].append(grade)
    
    for subject, grade in semester2.items():
        all_grades[subject].append(grade)
    
    subject_averages = {subject: sum(grades) / len(grades) 
                       for subject, grades in all_grades.items()}
    combined_gpa = sum(subject_averages.values()) / len(subject_averages)
    
    common_subjects = list(set(semester1.keys()) & set(semester2.keys()))
    
    if common_subjects:
        semester1_avg = sum(semester1[subject] for subject in common_subjects) / len(common_subjects)
        semester2_avg = sum(semester2[subject] for subject in common_subjects) / len(common_subjects)
        
        if semester2_avg > semester1_avg + 0.1:
            trend = "improving"
        elif semester2_avg < semester1_avg - 0.1:
            trend = "declining"
        else:
            trend = "stable"
    else:
        trend = "insufficient_data"
    
    return {
        "combined_gpa": round(combined_gpa, 2),
        "grade_trend": trend,
        "common_subjects": sorted(common_subjects)
    }

# Example usage
if __name__ == "__main__":
    semester1 = {"Math": 3.7, "Physics": 3.3, "Chemistry": 3.5, "Biology": 3.8}
    semester2 = {"Math": 3.9, "Physics": 3.1, "History": 3.6, "Literature": 3.4}
    
    result = merge_student_grades(semester1, semester2)
    print(result)

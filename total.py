def get_grade(score):
    """
    Convert a numeric score (0-100) into a letter grade.
    
    Parameters:
        score (int): Score between 0 and 100.
    
    Returns:
        str: Letter grade ('A', 'B', 'C', 'D', 'F').
    """
    if score >= 90:
        return 'A'
    elif score >= 80:
        return 'B'
    elif score >= 70:
        return 'C'
    elif score >= 60:
        return 'D'
    
    else:
        return 'F'


def collect_scores(n):
    """
    Collect n valid integer scores from the user, ensuring each is between 0 and 100.
    
    Parameters:
        n (int): Number of scores to collect.
    
    Returns:
        list: List of integer scores.
    """
    scores = []
    for i in range(n):
        while True:
            try:
                score = int(input(f"Enter score for student {i+1}: "))
                if 0 <= score <= 100:
                    scores.append(score)
                    break
                else:
                    print("Score must be between 0 and 100. Try again.")
            except ValueError:
                print("Invalid input. Please enter an integer.")
    return scores


def generate_report(scores):
    """
    Generate a report with highest, lowest, average score, and count of passing students.
    
    Parameters:
        scores (list): List of integer scores.
    
    Returns:
        dict: Report containing 'highest', 'lowest', 'mean', 'passed_count'.
    """
    highest = max(scores)
    lowest = min(scores)
    mean = sum(scores) / len(scores)
    passed_count = sum(1 for score in scores if score >= 50)
    
    return {
        'highest': highest,
        'lowest': lowest,
        'mean': mean,
        'passed_count': passed_count
    }


# Main Program
try:
    num_students = int(input("How many students are there? "))
    if num_students <= 0:
        print("Number of students must be positive.")
    else:
        scores = collect_scores(num_students)
        report = generate_report(scores)

        print("\n--- Student Scores ---")
        for i, score in enumerate(scores, 1):
            print(f"Student {i}: {score} ({get_grade(score)})")
        
        print("\n--- Report ---")
        print(f"Highest Score: {report['highest']}")
        print(f"Lowest Score: {report['lowest']}")
        print(f"Average Score: {report['mean']:.2f}")
        print(f"Number of Students Passed: {report['passed_count']}")

except ValueError:
    print("Invalid input for number of students.")
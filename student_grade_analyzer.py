"""Mini Portfolio II - Python | Angelica Coolbaugh"""
from statistics import mean


def collect_grades():
    """Read comma-separated grades and return a list of valid scores."""
    while True:
        raw = input('Enter grades separated by commas: ')
        try:
            grades = []
            for item in raw.split(','):
                score = float(item.strip())
                if not 0 <= score <= 100:
                    raise ValueError('Grades must be between 0 and 100.')
                grades.append(score)
            return grades
        except ValueError:
            print('Please enter numeric grades between 0 and 100.')


def letter_grade(average):
    """Return a letter grade using a standard grading scale."""
    if average >= 90:
        return 'A'
    elif average >= 80:
        return 'B'
    elif average >= 70:
        return 'C'
    elif average >= 60:
        return 'D'
    return 'F'


def display_results(name, grades):
    """Calculate and display a summary of the student's grades."""
    average = mean(grades)
    print(f'\nGrade report for {name}')
    print(f'Assignments: {len(grades)}')
    print(f'Average: {average:.2f}%')
    print(f'Highest grade: {max(grades):.2f}%')
    print(f'Lowest grade: {min(grades):.2f}%')
    print(f'Letter grade: {letter_grade(average)}')


def main():
    """Coordinate user input, grade processing, and output."""
    print('Welcome to the Student Grade Analyzer!')
    name = input('Enter your name: ').strip() or 'Student'
    grades = collect_grades()
    display_results(name, grades)


# Run the program only when this file is executed directly.
if __name__ == '__main__':
    main()

"""Mini Portfolio II - Python | Angelica Coolbaugh"""

# Import mean from Python's statistics module to calculate the average.
from statistics import mean


def collect_grades():
    """Read comma-separated grades and return a list of valid scores."""
    # Keep asking for grades until the user enters valid information.
    while True:
        raw = input('Enter grades separated by commas: ')
        try:
            # Create an empty list to store the grades for this attempt.
            grades = []

            # Split the input string at each comma and process each grade.
            for item in raw.split(','):
                # Remove extra spaces and convert the string into a number.
                score = float(item.strip())

                # Make sure each grade is within the acceptable range.
                if not 0 <= score <= 100:
                    raise ValueError('Grades must be between 0 and 100.')

                # Add the valid numerical grade to the list.
                grades.append(score)

            # Return the completed list and exit the loop.
            return grades
        except ValueError:
            # Handle invalid input without crashing the program.
            print('Please enter numeric grades between 0 and 100.')


def letter_grade(average):
    """Return a letter grade using a standard grading scale."""
    # Check grade thresholds from highest to lowest to find the correct letter.
    if average >= 90:
        return 'A'
    elif average >= 80:
        return 'B'
    elif average >= 70:
        return 'C'
    elif average >= 60:
        return 'D'

    # Any average below 60 receives an F.
    return 'F'


def display_results(name, grades):
    """Calculate and display a summary of the student's grades."""
    # Use the statistics module to calculate the average of the list.
    average = mean(grades)

    # Use f-strings to personalize the report and format scores to two decimals.
    print(f'\nGrade report for {name}')

    # Use len(), max(), and min() to summarize the grades stored in the list.
    print(f'Assignments: {len(grades)}')
    print(f'Average: {average:.2f}%')
    print(f'Highest grade: {max(grades):.2f}%')
    print(f'Lowest grade: {min(grades):.2f}%')

    # Call the letter_grade function to convert the average into a letter.
    print(f'Letter grade: {letter_grade(average)}')


def main():
    """Coordinate user input, grade processing, and output."""
    print('Welcome to the Student Grade Analyzer!')

    # Remove extra spaces from the name and use Student if the input is blank.
    name = input('Enter your name: ').strip() or 'Student'

    # Collect the grades and pass the name and list to the reporting function.
    grades = collect_grades()
    display_results(name, grades)


# Run the program only when this file is executed directly.
if __name__ == '__main__':
    main()

def find_total_students(average, score_range=(0, 10)):
    # Initialize variables
    min_score, max_score = score_range
    n = 1  # Start with 1 student

    while True:
        # Calculate the possible range of total scores
        min_total_score = n * average
        max_total_score = n * (average + 0.001)

        # Check if there exists an integer total score within the range
        for total_score in range(int(min_total_score), int(max_total_score) + 1):
            # Verify if the total score is achievable with the given score range
            if min_score <= total_score <= max_score:
                return n  # Return the total number of students

        # Increment the number of students and try again
        n += 1

# Example usage
average = 7.345  # Example average value
result = find_total_students(average)
print(result)
import os
import requests

# Function to fetch all exercises from the ExerciseDB API
def get_all_exercises():
    # API endpoint for fetching all exercises
    api_url = "https://exercisedb.p.rapidapi.com/exercises"

    # Headers with your RapidAPI key
    headers = {
        "X-RapidAPI-Key": os.environ.get("RAPIDAPI_KEY", ""),
        "X-RapidAPI-Host": "exercisedb.p.rapidapi.com"
    }

    # Make the GET request to fetch all exercises
    response = requests.get(api_url, headers=headers)

    # Check if the request was successful
    if response.status_code == 200:
        exercise_data = response.json()
        # Loop through the data and print exercise names
        for exercise in exercise_data:
            print(exercise['name'])
    else:
        print(f"Failed to fetch exercises. Status code: {response.status_code}")

# Main execution
if __name__ == "__main__":
    get_all_exercises()

import csv
import random
import sys
import os

def load_dataset_from_csv(filename):
    dataset = []
    try:
        with open(filename, mode='r', encoding='utf-8') as file:
            reader = csv.DictReader(file)
            for row in reader:
                genre_list = [g.strip().lower() for g in row.get('genre', '').split(',')]
                dataset.append({
                    "title": row.get('title', 'Unknown Title'),
                    "genre": genre_list,
                    "mood": row.get('mood', '').strip().lower()
                })
        print(f"Successfully loaded {len(dataset)} items from {filename}.\n")
    except FileNotFoundError:
        print(f"Error: The file '{filename}' was not found.")
        print("Please ensure the dataset file exists in the same directory.")
        sys.exit(1)
    except Exception as e:
        print(f"An error occurred while loading the dataset: {e}")
        sys.exit(1)
    return dataset
def get_recommendations(user_input, dataset):
    keywords = [word.strip().lower() for word in user_input.replace(',', ' ').split()]
    matches = []
    for item in dataset:
        match_score = 0
        for genre in item["genre"]:
            if genre in keywords:
                match_score += 1
        if item["mood"] in keywords:
            match_score += 1
        if match_score > 0:
            matches.append((item, match_score))
    matches.sort(key=lambda x: x[1], reverse=True)
    return [match[0] for match in matches]
def main():
    print("Welcome to the Movie Recommendation System!")
    script_dir = os.path.dirname(os.path.abspath(__file__))
    dataset_file = os.path.join(script_dir, "movies_dataset.csv")
    movies = load_dataset_from_csv(dataset_file)
    
    if not movies:
        print("Dataset is empty. Exiting.")
        sys.exit(1)
        
    print("Tell us what you're looking for.")
    print("You can enter genres (e.g., action, comedy, sci-fi, drama, animation)")
    print("or moods (e.g., dark, lighthearted, epic, mind-bending, heartwarming).")
    print("Type 'exit' or 'quit' to leave the program.\n")
    while True:
        user_input = input("Enter your preferences (e.g., 'sci-fi action', 'lighthearted comedy'): ")
        if user_input.lower() in ['exit', 'quit']:
            print("Thank you for using the Recommendation System. Goodbye!")
            break
        if not user_input.strip():
            print("Please enter a valid preference.\n")
            continue
        recommendations = get_recommendations(user_input, movies)
        if recommendations:
            print("\nHere are your top recommendations:")
            for i, rec in enumerate(recommendations[:5], 1):
                genres_str = ", ".join(rec["genre"]).title()
                print(f"{i}. {rec['title']} - Genres: {genres_str} | Mood: {rec['mood'].title()}")
            print()
        else:
            print("\nWe couldn't find an exact match for your preferences.")
            print("Here are a few general recommendations you might enjoy:")
            sample_size = min(3, len(movies))
            general_recs = random.sample(movies, sample_size)
            for i, rec in enumerate(general_recs, 1):
                genres_str = ", ".join(rec["genre"]).title()
                print(f"{i}. {rec['title']} - Genres: {genres_str} | Mood: {rec['mood'].title()}")
            print()
if __name__ == "__main__":
    main()
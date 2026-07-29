# Simple Movie Recommendation System (Content-Based Filtering)

# Sample movie data: name -> set of genres
movies = {
    "The Karthikeya 2": {"Sci-Fi", "Action"},
    "Passenger": {"Sci-Fi", "Thriller"},
    "Titanic": {"Romance", "Drama"},
    "Arjun reddy": {"Romance", "Drama"},
    "Avengers": {"Action", "Sci-Fi"},
    "John Wick": {"Action", "Thriller"},
    "100% love": {"Romance", "Musical"},
    "Interstellar": {"Sci-Fi", "Drama"},
}

def recommend(liked_movie, top_n=3):
    if liked_movie not in movies:
        print("Movie not found in database.")
        return

    target_genres = movies[liked_movie]
    scores = {}

    for movie, genres in movies.items():
        if movie == liked_movie:
            continue
        # score = number of overlapping genres
        overlap = len(target_genres & genres)
        if overlap > 0:
            scores[movie] = overlap

    # sort movies by score, highest first
    ranked = sorted(scores.items(), key=lambda x: x[1], reverse=True)

    print(f"\nBecause you liked '{liked_movie}', you might also like:")
    for movie, score in ranked[:top_n]:
        print(f"- {movie} (matching genres: {movies[liked_movie] & movies[movie]})")


# Example usage
liked = input("Enter a movie you like: ")
recommend(liked)
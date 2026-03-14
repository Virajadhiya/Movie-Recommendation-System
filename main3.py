# main.py
from movies_data import movies

def parse_range(input_str, default_min=0, default_max=100):
    """Parses user input like '80-95', '80', '8-9', or ''. Returns (min, max)."""
    if not input_str.strip():
        return default_min, default_max

    parts = input_str.split('-')
    try:
        if len(parts) == 2:
            return float(parts[0]), float(parts[1])
        elif len(parts) == 1:
            return float(parts[0]), default_max
    except ValueError:
        pass
    return default_min, default_max


def recommend_movies(movies, name_query, genres, languages, rating_range, popularity_range):
    """Filter movies based on user preferences."""
    name_query = name_query.strip().lower()
    matched = []

    for name, popularity, rating, genre, language in movies:

        if name_query and name_query not in name.lower():
            continue

        if genres and genre.lower() not in genres:
            continue

        if languages and language.lower() not in languages:
            continue

        if not (rating_range[0] <= rating <= rating_range[1]):
            continue
        if not (popularity_range[0] <= popularity <= popularity_range[1]):
            continue

        matched.append((name, popularity, rating, genre, language))

    return matched


def recommend_similar(movies, languages, genres):
    """Suggest top movies by weighted score (rating × 10 + popularity)."""
    scored = sorted(
        movies,
        key=lambda m: (m[2] * 10 + m[1]),
        reverse=True
    )

    suggestions = []
    for m in scored:
        if (not languages or m[4].lower() in languages) or (not genres or m[3].lower() in genres):
            suggestions.append(m)
        if len(suggestions) >= 6:
            break

    return suggestions


print("\n🎬 Movie Recommender System\n")

name_query = input("Enter movie name (partial or full): ").strip()
genre_input = input("Enter genre(s) (optional, comma-separated): ").lower().strip()
language_input = input("Enter language(s) (optional, comma-separated): ").lower().strip()
rating_input = input("Enter rating range(s) (optional, e.g., 8-9, 8 means ≥8): ").strip()
popularity_input = input("Enter popularity range (optional, e.g., 70-95, 80 means ≥80): ").strip()

genres = [g.strip() for g in genre_input.split(',') if g.strip()] if genre_input else []
languages = [l.strip() for l in language_input.split(',') if l.strip()] if language_input else []

rating_range = parse_range(rating_input, 0, 10)
popularity_range = parse_range(popularity_input, 0, 100)

matched = recommend_movies(movies, name_query, genres, languages, rating_range, popularity_range)

if matched:
    print(f"\n✅ Matched Movies ({len(matched)}):\n")
    for name, popularity, rating, genre, language in matched:
        print(f"{name} ({language}) | {genre} | Rating: {rating} | Popularity: {popularity}")
else:
    print("\n❌ No movies found with the given filters.")

suggestions = recommend_similar(movies, languages, genres)

matched_names = {m[0] for m in matched}
unique_suggestions = [s for s in suggestions if s[0] not in matched_names]

unique_suggestions = unique_suggestions[:7]

if unique_suggestions:
    print("\n💡 You might also like:\n")
    for name, popularity, rating, genre, language in unique_suggestions:
        print(f"{name} ({language}) | {genre} | Rating: {rating} | Popularity: {popularity}")


# | Operation                           | Data Structure Used    | Time Complexity |
# | ----------------------------------- | ---------------------- | --------------- |
# | Build Index                         | Hash Map + Set         | O(N)            |
# | Search by Name                      | Linear Search          | O(N)            |
# | Filter by Genre/Language            | Set Union/Intersection | O(M)            |
# | Range Filtering (Rating/Popularity) | Set Union              | O(R)            |
# | Recommendation Sorting              | Weighted Sort          | O(K log K)      |

# Where:
# N = total movies
# M = total movies in genre/language
# R = range span
# K = recommended movies count
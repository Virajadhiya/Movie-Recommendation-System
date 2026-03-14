from movies_data import movies

genre_index = {}
language_index = {}
rating_index = {}
popularity_index = {}

for idx, (name, popularity, rating, genre, language) in enumerate(movies):
    genre_index.setdefault(genre.lower(), set()).add(idx)
    language_index.setdefault(language.lower(), set()).add(idx)
    rating_index.setdefault(rating, set()).add(idx)
    popularity_index.setdefault(popularity, set()).add(idx)

def filter_movies(genre=None, language=None, min_rating=None, min_pop=None, max_pop=None):
    possible_sets = []

    if genre:
        possible_sets.append(genre_index.get(genre.lower(), set()))

    if language:
        possible_sets.append(language_index.get(language.lower(), set()))

    if min_rating is not None:
        valid = set()
        for r, mids in rating_index.items():
            if r >= min_rating:
                valid |= mids
        possible_sets.append(valid)

    if min_pop is not None:
        valid = set()
        for p, mids in popularity_index.items():
            if max_pop is not None:
                if min_pop <= p <= max_pop:
                    valid |= mids
            elif p >= min_pop:
                valid |= mids
        possible_sets.append(valid)

    if not possible_sets:
        matched = set(range(len(movies))) 
    else:
        matched = possible_sets[0]
        for s in possible_sets[1:]:
            matched &= s

    return [movies[i] for i in matched]


def main():
    print("\n Welcome to Movie Recommender System :\n")

    genre = input("Enter genre (e.g. Action, Drama, Sci-Fi): ").strip() or None
    language = input("Enter language (e.g. English, Hindi, Telugu): ").strip() or None

    rating_input = input("Enter minimum rating (e.g. 8 or 9): ").strip()
    min_rating = int(rating_input) if rating_input else None

    pop_input = input("Enter popularity (e.g. 80 or 70-100): ").strip()
    min_pop, max_pop = None, None
    if "-" in pop_input:
        try:
            min_pop, max_pop = map(int, pop_input.split("-"))
        except ValueError:
            min_pop = max_pop = None
    elif pop_input:
        try:
            min_pop = int(pop_input)
        except ValueError:
            min_pop = None

    filtered = filter_movies(genre, language, min_rating, min_pop, max_pop)

    if not filtered:
        print("\n No movies found with these filters.")
    else:
        filtered.sort(key=lambda m: (m[2], m[1]), reverse=True)
        print("\n Top Recommended Movies:\n")
        for name, pop, rate, gen, lang in filtered:
            print(f"{name} ({lang}) | {gen} | Rating: {rate} | Popularity: {pop}")


if __name__ == "__main__":
    main()

from flask import Flask, render_template, request
from movies_data import movies
from collections import defaultdict

app = Flask(__name__)

# 1️.BUILDING INVERTED INDEXES

name_index = defaultdict(set)
genre_index = defaultdict(set)
language_index = defaultdict(set)

for i, (name, popularity, rating, genre, language) in enumerate(movies):
   
    for word in name.lower().split():
        name_index[word].add(i)
   
    genre_index[genre.lower()].add(i)
    language_index[language.lower()].add(i)


# 2️.RANGE PARSER FUNCTION

def parse_range(input_str, default_min=0, default_max=100):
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


# 3️.RECOMMEND FUNCTION USING INVERTED INDEXES

def recommend_movies(name_query, genres, languages, rating_range, popularity_range):
    
    candidates = set(range(len(movies)))

    if name_query:
        words = name_query.lower().split()
        name_matches = set()
        for word in words:
            if word in name_index:
                name_matches |= name_index[word]
        candidates &= name_matches  

    if genres:
        genre_matches = set()
        for g in genres:
            if g.lower() in genre_index:
                genre_matches |= genre_index[g.lower()]
        candidates &= genre_matches

    if languages:
        lang_matches = set()
        for l in languages:
            if l.lower() in language_index:
                lang_matches |= language_index[l.lower()]
        candidates &= lang_matches

    matched = []
    for idx in candidates:
        name, popularity, rating, genre, language = movies[idx]
        if not (rating_range[0] <= rating <= rating_range[1]):
            continue
        if not (popularity_range[0] <= popularity <= popularity_range[1]):
            continue
        matched.append((name, popularity, rating, genre, language))

    return matched


# 4️.WEIGHTED "YOU MIGHT ALSO LIKE"

def recommend_similar(languages, genres, exclude_names):
    scored = sorted(
        movies,
        key=lambda m: (m[2] * 10 + m[1]),  
        reverse=True
    )
    suggestions = []
    for m in scored:
        if m[0] in exclude_names:
            continue
        if (not languages or m[4].lower() in languages) or (not genres or m[3].lower() in genres):
            suggestions.append(m)
        if len(suggestions) >= 7:
            break
    return suggestions


# 5️.ROUTES

@app.route('/')
def home():
    all_genres = sorted({m[3].capitalize() for m in movies})
    all_languages = sorted({m[4].capitalize() for m in movies})
    return render_template('index.html', genres=all_genres, languages=all_languages)


@app.route('/recommend', methods=['POST'])
def recommend():
    name_query = request.form.get('name', '').strip()
    genres = request.form.getlist('genre')
    languages = request.form.getlist('language')
    rating_input = request.form.get('rating', '')
    popularity_input = request.form.get('popularity', '')

    rating_range = parse_range(rating_input, 0, 10)
    popularity_range = parse_range(popularity_input, 0, 100)

    matched = recommend_movies(name_query, genres, languages, rating_range, popularity_range)
    matched_names = {m[0] for m in matched}

    suggestions = recommend_similar([l.lower() for l in languages], [g.lower() for g in genres], matched_names)

    return render_template('results.html', matched=matched, suggestions=suggestions)

# 6.MAIN

if __name__ == '__main__':
    app.run(debug=True)

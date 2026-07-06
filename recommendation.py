import pickle

# Load Data
movies = pickle.load(open("netflix.pkl", "rb"))
similarity = pickle.load(open("similarity.pkl", "rb"))


def recommend(movie):
    movie = movie.lower()

    matches = movies[movies["title"].str.lower() == movie]

    if matches.empty:
        return []

    movie_index = matches.index[0]

    distances = similarity[movie_index]

    movie_list = sorted(
        list(enumerate(distances)),
        reverse=True,
        key=lambda x: x[1]
    )

    recommendations = []

    for i in movie_list[1:6]:
        recommendations.append(movies.iloc[i[0]].title)

    return recommendations
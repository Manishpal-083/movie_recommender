from sklearn.metrics.pairwise import cosine_similarity

def recommend(movie_title, df, tfidf_matrix):

    sim = cosine_similarity(tfidf_matrix)

    idx = df[df["title"].str.lower() == movie_title.lower()].index

    if len(idx) == 0:
        return "Movie not found"

    idx = idx[0]

    scores = list(enumerate(sim[idx]))
    scores = sorted(scores, key=lambda x: x[1], reverse=True)

    recs = []

    for i in scores[1:]:
        title = df.iloc[i[0]]["title"]
        recs.append(title)
        if len(recs) == 5:
            break

    return recs
import numpy as np
import skfuzzy as fuzz


def train_fuzzy(features, n_clusters=5):

    data = features.T

    cntr, u, _, _, _, _, _ = fuzz.cluster.cmeans(
        data,
        c=n_clusters,
        m=2,
        error=0.005,
        maxiter=1000,
        init=None
    )

    return cntr, u


def fuzzy_recommend(movie_title, df, u):

    idx = df[df["title"].str.lower() == movie_title.lower()].index

    if len(idx) == 0:
        return "Movie not found"

    idx = idx[0]

    movie_cluster = np.argmax(u[:, idx])

    cluster_membership = u[movie_cluster]

    top_indices = np.argsort(cluster_membership)[::-1]

    recs = []
    seen = set()

    for i in top_indices:

        title = df.iloc[i]["title"]

        if title.lower() != movie_title.lower() and title not in seen:

            recs.append(title)
            seen.add(title)

        if len(recs) == 5:
            break

    return recs
import pandas as pd
import ast
from sklearn.feature_extraction.text import TfidfVectorizer

def preprocess():

    df = pd.read_csv("movies.csv")

    df["genres"] = df["genres"].apply(ast.literal_eval)
    df["keywords"] = df["keywords"].apply(ast.literal_eval)

    df["genre_text"] = df["genres"].apply(lambda x: " ".join(map(str, x)))
    df["keyword_text"] = df["keywords"].apply(lambda x: " ".join(x))

    df["combined"] = (
        df["overview"].fillna("") + " " +
        df["genre_text"] + " " +
        df["keyword_text"]
    )

    tfidf = TfidfVectorizer(stop_words="english")

    tfidf_matrix = tfidf.fit_transform(df["combined"])

    return df, tfidf_matrix
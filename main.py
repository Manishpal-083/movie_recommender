from fetch_data import fetch_movies
from preprocess import preprocess
from recommend import recommend

fetch_movies(pages=10)

df, features = preprocess()

movie = input("Enter movie name: ")

rec = recommend(movie, df, features)

print("Hybrid Recommendations:")
for r in rec:
    print(r)
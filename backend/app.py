from flask import Flask, jsonify
import pandas as pd

app = Flask(__name__)
movies = pd.DataFrame({
    "title": ["The Matrix", "Inception", "Interstellar", "Avatar", "Titanic"],
    "genre": ["Sci-Fi", "Sci-Fi", "Sci-Fi", "Action", "Romance"]
})

@app.route("/recommend/<movie_name>")
def recommend(movie_name):
    results = movies[movies['title'].str.contains(movie_name, case=False)]
    return jsonify(results.to_dict(orient="records"))

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

import os
from flask import Flask, render_template

app = Flask(__name__)

# ===== Beddel hna =====
NAME = "Bestie"
MESSAGE = """Happy birthday, my dear!
May your year be full of joy,
as much as you bring into my life.
You are not just my friend, you are my sister."""
# ======================

@app.route("/")
def home():
    folder = os.path.join(app.static_folder, "photos")
    photos = sorted(f for f in os.listdir(folder)
                    if f.lower().endswith((".jpg", ".jpeg", ".png", ".webp", ".gif")))
    has_song = os.path.exists(os.path.join(app.static_folder, "song.mp3"))
    return render_template("index.html", name=NAME, message=MESSAGE,
                           photos=photos, has_song=has_song)

if __name__ == "__main__":
    app.run(debug=True)

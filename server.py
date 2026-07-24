"""
Tiny local server that does two jobs:

1. Serves index.html so you can open the page at http://localhost:5000
   (opening it this way, instead of double-clicking the file, avoids
   browser file:// restrictions and lets the /speak endpoint work).

2. Provides GET /speak?text=... which generates real Bangla speech
   using gTTS (same engine your Python tts.py already uses) and
   returns it as an MP3 file. The page plays this audio directly,
   so it no longer depends on Windows having a Bangla voice installed.

Install once:
    pip install flask gtts

Run:
    python server.py

Then open in Chrome:
    http://localhost:5000
"""

import io
from flask import Flask, request, send_file, Response
from gtts import gTTS

app = Flask(__name__, static_folder=".", static_url_path="")


@app.route("/")
def index():
    return app.send_static_file("index.html")


@app.route("/speak")
def speak():
    text = request.args.get("text", "").strip()
    if not text:
        return Response("no text provided", status=400)

    try:
        tts = gTTS(text=text, lang="bn", slow=False)
        buf = io.BytesIO()
        tts.write_to_fp(buf)
        buf.seek(0)
        return send_file(buf, mimetype="audio/mpeg")
    except Exception as e:
        return Response(f"tts error: {e}", status=500)


if __name__ == "__main__":
    print("Server running: open http://localhost:5000 in Chrome")
    app.run(host="0.0.0.0", port=5000, debug=False)

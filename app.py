from flask import Flask, request, send_file
import moviepy.editor as mp
import os

app = Flask(__name__)

@app.route("/upload", methods=["POST"])
def upload_video():
    video = request.files["video"]
    filename = "input.mp4"
    output = "output.mp4"
    video.save(filename)

    # Potong 30 detik pertama video
    clip = mp.VideoFileClip(filename).subclip(0, 30)
    clip.write_videofile(output, codec="libx264", audio_codec="aac")

    return send_file(output, as_attachment=True)

@app.route("/", methods=["GET"])
def home():
    return "AutoClip backend aktif!"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

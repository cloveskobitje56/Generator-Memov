import os
from flask import Flask, render_template, request
from PIL import Image, ImageDraw, ImageFont

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():

    if request.method == "POST":
        file = request.files["image"]


        img = Image.open(file).convert("RGB")
        risi = ImageDraw.Draw(img)

        zgornjiText = request.form["top"]
        spodnjiText = request.form["bottom"]


        font_size = max(21, img.width // 12)
        font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf", font_size)

        risi.text(
            (img.width // 2, 19),
            zgornjiText.upper(),
            font = font,
            fill="white",
            stroke_width=3,
            stroke_fill="black",
            anchor="mt"
        )

        risi.text(
            (img.width // 2, img.height - 19),
            spodnjiText.upper(),
            font = font,
            fill="white",
            stroke_width=3,
            stroke_fill="black",
            anchor="mb"
        )

        img.save("static/meme.jpg")

        return render_template("index.html", meme=True)
    
    return render_template("index.html", meme = False)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))
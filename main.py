from flask import Flask, render_template
import requests

app = Flask(__name__)

@app.route("/")
def index():
    endpoint = "https://api.npoint.io/212b37f1b57ff68881d3"
    request = requests.get(url=endpoint)
    all_posts = request.json()
    return render_template('index.html', header_image='home-bg.jpg', posts=all_posts)

@app.route("/about")
def about():
    return render_template('about.html', header_image='about-bg.jpg')

@app.route("/contact")
def contact():
    return render_template('contact.html', header_image='contact-bg.jpg')

@app.route("/<int:post_id>")
def blogpost(post_id):
    endpoint = "https://api.npoint.io/212b37f1b57ff68881d3"
    request = requests.get(url=endpoint)
    r = request.json()

    post = None
    for p in r:
        if p["id"] == post_id:
            post = p
            break

    if not post:
        return "Post not found", 404

    return render_template('post.html',
                           title=post["title"],
                           subtitle=post["subtitle"],
                           body=post["body"],
                           id=post["id"])

if __name__ == '__main__':
    app.run(debug=True)

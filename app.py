from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def home():
    # Edit these URLs to your own social profiles
    return render_template(
        "index.html",
        linkedin_url="https://www.linkedin.com/in/abdul-kadir-momin-66403a228/",
        github_url="https://github.com/Abdulkadirmomin",
        instagram_url="https://www.instagram.com/abkadir4374/"
    )

@app.route("/about")
def about():
    return render_template("about.html")

@app.route("/services")
def services():
    return render_template("services.html")

@app.route("/faq")
def faq():
    return render_template("faq.html")


# Support direct requests to '/faq.html' (some users open templates directly)
@app.route("/faq.html")
def faq_html():
    return render_template("faq.html")

@app.route("/contact")
def contact():
    return render_template("contact.html")

if __name__ == "__main__":
    app.run(debug=True)

from flask import Flask, render_template_string

app = Flask(__name__)

HTML = """
<!doctype html>
<html lang=\"en\">
<head>
  <meta charset=\"utf-8\">
  <title>Landing Page</title>
  <meta name=\"viewport\" content=\"width=device-width, initial-scale=1\">
  <style>
    body {font-family: Arial, sans-serif; text-align:center; padding:50px;}
    h1 {color:#333;}
    .btn {display:inline-block; padding:10px 20px; margin-top:20px; background:#0066cc; color:#fff; text-decoration:none; border-radius:4px;}
  </style>
</head>
<body>
  <h1>Welcome to Our Site</h1>
  <p>This is a simple landing page built with Flask.</p>
  <a href="#" class="btn">Get Started</a>
</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(HTML)

if __name__ == "__main__":
    app.run(debug=True)

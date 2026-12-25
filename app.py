from flask import Flask, request, render_template_string
import requests

app = Flask(__name__)

PAGE = """
<meta name="viewport" content="width=device-width, initial-scale=1">
<style>
  body { font-family: Segoe UI, sans-serif; background: #0d1117; color: #e6edf3;
         max-width: 700px; margin: 60px auto; padding: 0 20px; text-align: center; }
  h1 { font-size: 48px; color: #58a6ff; }
  input { width: 70%; padding: 12px; border-radius: 8px; border: 1px solid #30363d;
          background: #161b22; color: white; }
  button { padding: 12px 24px; border: 0; border-radius: 8px;
           background: #238636; color: white; cursor: pointer; }
  ul { list-style: none; padding: 16px; background: #161b22; border-radius: 8px; }
</style>
<h1>RepoReady</h1>
<form>
  <input name="link" size="60" placeholder="GitHub repo link paste kar" required>
  <button>Check</button>
</form>

{% if error %}
  <p>{{ error }}</p>
{% endif %}

{% if info %}
  <h2>{{ info.name }}</h2>
  <p>{{ info.description }}</p>
  <h2>Score: {{ score }} / 100</h2>
  <ul>
    {% for tip in tips %}
      <li>{{ tip }}</li>
    {% endfor %}
  </ul>
{% endif %}
"""


@app.route("/")
def home():
    link = request.args.get("link")
    if not link:
        return render_template_string(PAGE)

    parts = link.strip().rstrip("/").split("/")
    repo = "/".join(parts[-2:])
    url = "https://api.github.com/repos/" + repo

    response = requests.get(url)
    if response.status_code != 200:
        return render_template_string(PAGE, error="Repo sapdla nahi. Link check kar.")

    info = response.json()
    score = 0
    tips = []

    if requests.get(url + "/readme").status_code == 200:
        score += 50
    else:
        tips.append("README file add kar")

    if info.get("description"):
        score += 25
    else:
        tips.append("Repo la description de")

    if info.get("license"):
        score += 25
    else:
        tips.append("License add kar")

    if score == 100:
        tips.append("Sagla barobar aahe! 🎉")

    return render_template_string(PAGE, info=info, score=score, tips=tips)


if __name__ == "__main__":
    app.run()

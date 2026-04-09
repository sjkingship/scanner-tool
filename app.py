from flask import Flask, request, render_template_string

app = Flask(__name__)

HTML = """
<h2>File Scanner Tool</h2>
<form method="post" enctype="multipart/form-data">
    <input type="file" name="file"><br><br>
    <input type="text" name="keyword" placeholder="Enter keyword"><br><br>
    <button type="submit">Scan</button>
</form>
<pre>{{ results }}</pre>
"""

@app.route("/", methods=["GET", "POST"])
def index():
    results = ""
    if request.method == "POST":
        file = request.files["file"]
        keyword = request.form["keyword"].lower()

        if file:
            content = file.read().decode(errors="ignore").splitlines()

            for i, line in enumerate(content, start=1):
                if keyword in line.lower():
                    results += f"Line {i}: {line}\n"

    return render_template_string(HTML, results=results)

if __name__ == "__main__":
    app.run(debug=True)


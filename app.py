from flask import Flask, render_template, request, jsonify
from ai_engine import analyze_project

app = Flask(__name__)


# Home page
@app.route("/")
def home():
    return render_template("index.html")


# AI Analysis API
@app.route("/api/analyze", methods=["POST"])
def analyze():

    try:

        # Receive frontend data
        data = request.get_json()

        if not data:
            return jsonify({"error": "Invalid request"}), 400

        project_description = data.get("project_description", "").strip()

        # Validate input
        if not project_description:
            return jsonify({
                "error": "Please enter a project description"
            }), 400

        if len(project_description) > 10000:
            return jsonify({
                "error": "Project description is too long"
            }), 400

        # Call AI engine
        result = analyze_project(project_description)

        return jsonify(result), 200

    except Exception as e:

        print("Error:", str(e))

        return jsonify({
            "error": "Something went wrong during analysis. Please try again."
        }), 500


if __name__ == "__main__":
    app.run(debug=True)
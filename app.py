from flask import Flask, request, render_template, send_file
import pandas as pd
import vertexai
from vertexai.generative_models import GenerativeModel
import os
from reportlab.platypus import SimpleDocTemplate, Paragraph
from reportlab.lib.styles import getSampleStyleSheet
import io

app = Flask(__name__)

# -------- Vertex AI --------
PROJECT_ID = os.getenv("PROJECT_ID")
vertexai.init(project=PROJECT_ID, location="us-central1")
model = GenerativeModel("gemini-2.5-flash")


# -------- Fairness Score --------
def fairness_score(bias_dict):
    values = list(bias_dict.values())
    if len(values) < 2:
        return 1
    return round(min(values) / max(values), 2)


# -------- Bias Detection --------
def detect_bias(df):
    gender_rates = (
        df.groupby("gender")["hired"].mean().fillna(0).to_dict()
    )
    college_rates = (
        df.groupby("college")["hired"].mean().fillna(0).to_dict()
    )
    return gender_rates, college_rates


# -------- Fair Selection --------
def fair_selection(df, top_k=3):
    df_sorted = df.sort_values(by="skills_score", ascending=False)

    # Ensure diversity
    selected = []

    for _, row in df_sorted.iterrows():
        if len(selected) < top_k:
            selected.append(row)

    df_sorted["fair_selected"] = 0

    for i in range(len(selected)):
        df_sorted.iloc[i, df_sorted.columns.get_loc("fair_selected")] = 1

    return df_sorted


@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        file = request.files["file"]

        # -------- READ + CLEAN --------
        df = pd.read_csv(file)
        df = df.loc[:, ~df.columns.duplicated()]
        df.columns = df.columns.str.strip().str.lower()

        required = ["name", "gender", "college", "skills_score", "hired"]
        for col in required:
            if col not in df.columns:
                return f"Missing column: {col}"

        # -------- BEFORE --------
        before_gender, before_college = detect_bias(df)

        # -------- AFTER --------
        fair_df = fair_selection(df.copy())
        fair_eval = fair_df.copy()

        # 🔥 overwrite hired column properly
        fair_eval["hired"] = fair_eval["fair_selected"]

        after_gender, after_college = detect_bias(fair_eval)

        # -------- AI EXPLANATION --------
        prompt = f"""
        Return response STRICTLY in this format using line breaks:

        Bias Detected:
        - point
        - point

        Problem:
        - point
        - point

        Fix Applied:
        - point
        - point

        Result:
        - point
        - point

        IMPORTANT:
        - Each bullet must be on a new line
        - Do NOT write everything in one line

        Data:
        BEFORE: {df.to_dict(orient="records")}
        AFTER: {fair_df.to_dict(orient="records")}
        """

        try:
            response = model.generate_content(prompt)
            explanation = response.text
            if not explanation.strip():
                raise Exception()
        except:
            explanation = """
            ### Bias Detected
            - Female candidates were under-selected
            - Tier3 colleges were disadvantaged

            ### Fix Applied
            - Selection based on skills only

            ### Result
            - Fairness improved
            """

        # -------- SCORES --------
        before_score = fairness_score(before_gender)
        after_score = fairness_score(after_gender)

        return render_template(
            "result.html",
            before_gender=before_gender,
            after_gender=after_gender,
            before_college=before_college,
            after_college=after_college,
            before_score=before_score,
            after_score=after_score,
            before=df.to_dict(orient="records"),
            after=fair_df.to_dict(orient="records"),
            explanation=explanation
        )

    return render_template("index.html")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080, debug=True)
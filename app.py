from flask import Flask, render_template, request
import joblib
import numpy as np

app = Flask(__name__)

# ==========================
# Load Saved Files
# ==========================

model = joblib.load("heart_disease_model.pkl")
scaler = joblib.load("scaler.pkl")
feature_names = joblib.load("feature_names.pkl")


# ==========================
# Home Page
# ==========================

@app.route("/")
def home():
    return render_template("index.html")


# ==========================
# Prediction
# ==========================

@app.route("/predict", methods=["POST"])
def predict():

    age = int(request.form["Age"])

    sex = 0 if request.form["Sex"] == "Male" else 1

    resting_bp = float(request.form["RestingBP"])

    cholesterol = float(request.form["Cholesterol"])

    fasting_bs = 1 if request.form["FastingBS"] == "Yes" else 0

    max_hr = float(request.form["MaxHR"])

    oldpeak = float(request.form["Oldpeak"])

    chest_pain = 1 if request.form["ChestPainType"] == "ASY" else 0

    exercise_angina = 1 if request.form["ExerciseAngina"] == "Yes" else 0

    st_slope = 1 if request.form["ST_Slope"] == "Flat" else 0


    data = np.array([[
        age,
        sex,
        resting_bp,
        cholesterol,
        fasting_bs,
        max_hr,
        oldpeak,
        chest_pain,
        exercise_angina,
        st_slope
    ]])

    data = scaler.transform(data)

    prediction = model.predict(data)

    if prediction[0] == 1:

        result = "⚠️ Heart Disease Detected"

    else:

        result = "✅ No Heart Disease"

    return render_template(
        "index.html",
        prediction=result
    )


# ==========================
# Run Server
# ==========================

if __name__ == "__main__":
    app.run(debug=True)
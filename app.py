import pickle
import numpy as np
from flask import Flask, request, render_template

app = Flask(__name__)

# Load model and feature columns
with open("model.pkl", "rb") as f:
    model, feature_columns = pickle.load(f)

feature_columns = list(feature_columns)
locations = [col.replace("location_", "") for col in feature_columns if "location_" in col]


@app.route("/")
def home():
    return render_template("home.html")


@app.route("/predict")
def predict_page():
    return render_template("predict.html", locations=locations)


@app.route("/predict_result", methods=["POST"])
def predict():
    total_sqft = float(request.form["total_sqft"])
    bhk = int(request.form["bhk"])
    bath = int(request.form["bath"])
    location = request.form["location"]

    input_data = np.zeros(len(feature_columns))

    input_data[feature_columns.index("total_sqft")] = total_sqft
    input_data[feature_columns.index("bhk")] = bhk
    input_data[feature_columns.index("bath")] = bath

    loc_column = "location_" + location
    if loc_column in feature_columns:
        input_data[feature_columns.index(loc_column)] = 1

    prediction = model.predict([input_data])[0]

    if prediction >= 100:
        price_in_crore = prediction / 100
        display_price = f"{round(price_in_crore, 2)} Crores"
    else:
        display_price = f"{round(prediction, 2)} Lakhs"

    return render_template(
        "predict.html",
        prediction_text=f"Estimated Price: ₹ {display_price}",
        locations=locations,
        total_sqft=total_sqft,
        bhk=bhk,
        bath=bath,
        location=location
    )



@app.route("/dashboard")
def dashboard():
    return render_template("dashboard.html")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)

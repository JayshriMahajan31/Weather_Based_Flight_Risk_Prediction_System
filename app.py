from flask import Flask,render_template, request,jsonify
import pickle
import numpy as np

app = Flask(__name__)

model = pickle.load(open("model.pkl", "rb"))

risk_labels = {
    0: "Low Risk",
    1: "Medium Risk",
    2: "High Risk"
}

@app.route("/")
def home():
    return render_template("index.html")


@app.route('/predict', methods=['POST'])
def predict():

    temperature = float(request.form['temperature'])
    wind_speed = float(request.form['wind_speed'])
    visibility = float(request.form['visibility'])
    humidity = float(request.form['humidity'])

    features = np.array([[temperature, wind_speed, visibility, humidity]])
    result=model.predict(features)

    '''return render_template(
         "index.html",
        prediction=result,
        temperature=temperature,
        wind_speed=wind_speed,
        visibility=visibility,
        humidity=humidity)'''

    #Simple risk logic
    '''if wind_speed > 50 or visibility < 2:
        risk = "HIGH RISK"
    elif wind_speed > 30 or visibility < 5:
        risk = "MEDIUM RISK"
    elif wind_speed > 20 or visibility < 4:
        risk = "LOW RISK"
    else:
        risk= "LOW" '''
    
    # Simple risk logic

    if temperature > 40 or wind_speed > 50 or visibility < 2 or humidity > 90:
        risk = "HIGH RISK"
    elif temperature > 35 or wind_speed > 30 or visibility < 5 or humidity > 80:
        risk = "MEDIUM RISK"
    elif temperature > 30 or wind_speed > 20 or visibility < 8 or humidity > 70:
            risk = "LOW RISK"
    else:
        risk = "SAFE"
    

    return render_template(
        "index.html",
        prediction=result,
        temperature=temperature,
        wind_speed=wind_speed,
        visibility=visibility,
        humidity=humidity
        )

    return render_template("index.html", prediction=risk)
    return jsonify({
        "Predicted Risk Level": risk_labels[prediction]
    })

if __name__ == "__main__":
    app.run(debug=True)
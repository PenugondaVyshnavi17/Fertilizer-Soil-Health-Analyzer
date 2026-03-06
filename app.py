from flask import Flask, request, render_template_string
import joblib
import numpy as np
from llm.llm_engine import generate_explanation

app = Flask(__name__)

# Load models
crop_model = joblib.load("models/crop_model.pkl")
fert_model = joblib.load("models/fertilizer_model.pkl")

# Load encoders
le_soil = joblib.load("models/le_soil.pkl")
le_region = joblib.load("models/le_region.pkl")
le_crop = joblib.load("models/le_crop.pkl")
le_fertilizer = joblib.load("models/le_fertilizer.pkl")

HTML_TEMPLATE = """

<!DOCTYPE html>
<html>

<head>

<title>Fertilizer & Soil Health Analyzer</title>

<style>

body{
font-family:'Segoe UI',sans-serif;
margin:0;
padding:0;
background:linear-gradient(135deg,#4CAF50,#2E7D32);
min-height:100vh;
display:flex;
justify-content:center;
align-items:center;
}

.container{
width:900px;
background:rgba(255,255,255,0.95);
padding:40px;
border-radius:15px;
box-shadow:0px 10px 25px rgba(0,0,0,0.2);
}

h2{
text-align:center;
color:#2E7D32;
margin-bottom:30px;
}

.form-grid{
display:grid;
grid-template-columns:1fr 1fr;
gap:20px;
}

label{
font-weight:600;
color:#333;
}

input,select{
width:100%;
padding:10px;
border-radius:8px;
border:1px solid #ccc;
margin-top:5px;
font-size:14px;
}

input:focus,select:focus{
outline:none;
border-color:#4CAF50;
box-shadow:0 0 5px #4CAF50;
}

.button-box{
text-align:center;
margin-top:25px;
}

button{
background:#4CAF50;
color:white;
padding:12px 30px;
font-size:16px;
border:none;
border-radius:10px;
cursor:pointer;
transition:0.3s;
}

button:hover{
background:#2E7D32;
transform:scale(1.05);
}

.result{
margin-top:30px;
padding:20px;
border-radius:10px;
background:#F1F8E9;
border-left:6px solid #4CAF50;
font-size:16px;
white-space:pre-wrap;
}

.error{
background:#ffebee;
border-left:6px solid #e53935;
}

.footer{
text-align:center;
margin-top:15px;
font-size:13px;
color:#777;
}

</style>

</head>

<body>

<div class="container">

<h2>🌱 Fertilizer & Soil Health Analyzer</h2>

<form method="POST">

<div class="form-grid">

<div>
<label>Nitrogen (N)</label>
<input type="number" name="N" min="1" required>
</div>

<div>
<label>Phosphorus (P)</label>
<input type="number" name="P" min="1" required>
</div>

<div>
<label>Potassium (K)</label>
<input type="number" name="K" min="1" required>
</div>

<div>
<label>Temperature (°C)</label>
<input type="number" name="temperature" required>
</div>

<div>
<label>Humidity (%)</label>
<input type="number" name="humidity" required>
</div>

<div>
<label>Soil pH</label>
<input type="number" step="0.1" name="ph" required>
</div>

<div>
<label>Rainfall (mm)</label>
<input type="number" name="rainfall" required>
</div>

<div>
<label>Soil Type</label>
<select name="soil_type">
<option>Loamy</option>
<option>Clay</option>
<option>Sandy</option>
<option>Black</option>
<option>Red</option>
</select>
</div>

<div>
<label>Region</label>
<select name="region">
<option>Telangana</option>
<option>Andhra Pradesh</option>
<option>Karnataka</option>
<option>Tamil Nadu</option>
<option>Maharashtra</option>
</select>
</div>

</div>

<div class="button-box">
<button type="submit">🔍 Analyze Soil</button>
</div>

</form>

{% if result %}
<div class="result">
{{result}}
</div>
{% endif %}

<div class="footer">
AI Powered Agriculture Assistant 🌾
</div>

</div>

</body>
</html>

"""


@app.route("/", methods=["GET", "POST"])
def home():

    result = ""

    if request.method == "POST":

        try:

            # Get values
            N = request.form.get("N")
            P = request.form.get("P")
            K = request.form.get("K")
            temperature = request.form.get("temperature")
            humidity = request.form.get("humidity")
            ph = request.form.get("ph")
            rainfall = request.form.get("rainfall")

            # Check missing values
            if not all([N,P,K,temperature,humidity,ph,rainfall]):
                result = "❌ Error: Please enter all soil values."
                return render_template_string(HTML_TEMPLATE,result=result)

            # Convert to float
            N=float(N)
            P=float(P)
            K=float(K)
            temperature=float(temperature)
            humidity=float(humidity)
            ph=float(ph)
            rainfall=float(rainfall)

            # Check invalid values
            if N<0 or P<0 or K<0 or ph<=0:
                result="❌ Error: Invalid soil values entered."
                return render_template_string(HTML_TEMPLATE,result=result)

            # Encode categorical
            soil = le_soil.transform([request.form["soil_type"]])[0]
            region = le_region.transform([request.form["region"]])[0]

            # ---------- Predict Crop ----------
            crop_features = np.array([[N,P,K,temperature,humidity,ph,rainfall,soil,region]])

            crop_pred = crop_model.predict(crop_features)
            crop_name = le_crop.inverse_transform(crop_pred)[0]

            # ---------- Predict Fertilizer ----------
            fert_features = np.array([[N,P,K,temperature,humidity,ph,rainfall,soil,region,crop_pred[0]]])

            fert_pred = fert_model.predict(fert_features)
            fertilizer_name = le_fertilizer.inverse_transform(fert_pred)[0]

            explanation = generate_explanation(N,P,K,ph,fertilizer_name)

            result=f"""
✅ Recommended Crop:
{crop_name}

✅ Recommended Fertilizer:
{fertilizer_name}

Explanation:

{explanation}
"""

        except Exception as e:

            result=f"❌ Error: {str(e)}"

    return render_template_string(HTML_TEMPLATE,result=result)


if __name__ == "__main__":
    app.run(debug=True)
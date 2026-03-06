import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import LabelEncoder
import joblib
import os

# Load dataset
data = pd.read_csv("dataset/soil_fertilizer_dataset_3000.csv")

# Label Encoders
le_soil = LabelEncoder()
le_region = LabelEncoder()
le_crop = LabelEncoder()
le_fertilizer = LabelEncoder()

# Encode columns
data["soil_type"] = le_soil.fit_transform(data["soil_type"])
data["region"] = le_region.fit_transform(data["region"])
data["crop"] = le_crop.fit_transform(data["crop"])
data["fertilizer"] = le_fertilizer.fit_transform(data["fertilizer"])

# ---------- Crop Prediction Model ----------
X_crop = data.drop(["crop", "fertilizer"], axis=1)
y_crop = data["crop"]

X_train_c, X_test_c, y_train_c, y_test_c = train_test_split(
    X_crop, y_crop, test_size=0.2, random_state=42
)

crop_model = RandomForestClassifier()
crop_model.fit(X_train_c, y_train_c)

# ---------- Fertilizer Prediction Model ----------
X_fert = data.drop("fertilizer", axis=1)
y_fert = data["fertilizer"]

X_train_f, X_test_f, y_train_f, y_test_f = train_test_split(
    X_fert, y_fert, test_size=0.2, random_state=42
)

fert_model = RandomForestClassifier()
fert_model.fit(X_train_f, y_train_f)

# Create models folder
if not os.path.exists("models"):
    os.makedirs("models")

# Save models
joblib.dump(crop_model, "models/crop_model.pkl")
joblib.dump(fert_model, "models/fertilizer_model.pkl")

# Save encoders
joblib.dump(le_soil, "models/le_soil.pkl")
joblib.dump(le_region, "models/le_region.pkl")
joblib.dump(le_crop, "models/le_crop.pkl")
joblib.dump(le_fertilizer, "models/le_fertilizer.pkl")

print("✅ Crop & Fertilizer Models Trained Successfully!")
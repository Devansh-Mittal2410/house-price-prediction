import pandas as pd
import numpy as np
import pickle
from sklearn.model_selection import train_test_split
from sklearn.metrics import r2_score
from sklearn.ensemble import RandomForestRegressor

# -----------------------------
# Load Dataset
# -----------------------------
df = pd.read_csv("data/housing.csv")

# Clean column names
df.columns = df.columns.str.strip()

# Drop unnecessary columns
df = df.drop(columns=["area_type", "availability", "society", "balcony"], errors="ignore")

# Drop missing values
df = df.dropna()

# -----------------------------
# Feature Engineering
# -----------------------------

# Extract BHK from size column
df["bhk"] = df["size"].apply(lambda x: int(str(x).split(" ")[0]))
df = df.drop("size", axis=1)

# Convert total_sqft
def convert_sqft(x):
    try:
        if isinstance(x, str) and "-" in x:
            tokens = x.split("-")
            return (float(tokens[0]) + float(tokens[1])) / 2
        return float(x)
    except:
        return np.nan

df["total_sqft"] = df["total_sqft"].apply(convert_sqft)
df = df.dropna()

# Remove unrealistic sqft per bhk
df = df[df["total_sqft"] / df["bhk"] >= 300]

# Clean location
df["location"] = df["location"].str.strip()

# Reduce rare locations
location_stats = df["location"].value_counts()
rare_locations = location_stats[location_stats <= 10].index
df["location"] = df["location"].apply(lambda x: "other" if x in rare_locations else x)

# -----------------------------
# Remove Price Outliers (Important)
# -----------------------------
def remove_price_outliers(df):
    df_out = pd.DataFrame()
    for key, subdf in df.groupby("location"):
        mean = np.mean(subdf.price)
        std = np.std(subdf.price)
        reduced_df = subdf[
            (subdf.price > (mean - std)) &
            (subdf.price <= (mean + std))
        ]
        df_out = pd.concat([df_out, reduced_df], ignore_index=True)
    return df_out

df = remove_price_outliers(df)

# -----------------------------
# One Hot Encoding
# -----------------------------
df = pd.get_dummies(df, columns=["location"], drop_first=True)

X = df.drop("price", axis=1)
y = df["price"]

# Save feature columns
feature_columns = X.columns

# -----------------------------
# Train Test Split
# -----------------------------
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# -----------------------------
# Train Random Forest Model
# -----------------------------
model = RandomForestRegressor(
    n_estimators=200,
    max_depth=20,
    random_state=42
)

model.fit(X_train, y_train)

# -----------------------------
# Evaluate
# -----------------------------
y_pred = model.predict(X_test)
print("R2 Score:", r2_score(y_test, y_pred))

# -----------------------------
# Save Model + Columns
# -----------------------------
with open("model.pkl", "wb") as f:
    pickle.dump((model, feature_columns), f)

print("Model saved successfully!")

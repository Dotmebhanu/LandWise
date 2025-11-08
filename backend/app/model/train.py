import pandas as pd
import xgboost as xgb
import joblib
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_percentage_error
import os

DATA_PATH = "infra/merged_training.csv"
OUT_PATH = "app/model/model.joblib"
os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)

if __name__ == "__main__":
    df = pd.read_csv(DATA_PATH)
    X = df[["circle_rate","demand_score","connectivity_index"]]
    y = df["market_price_per_sqyd"]
    X_train, X_val, y_train, y_val = train_test_split(X, y, test_size=0.2, random_state=42)
    model = xgb.XGBRegressor(n_estimators=150, max_depth=6, learning_rate=0.05)
    model.fit(X_train, y_train, eval_set=[(X_val,y_val)], early_stopping_rounds=15, verbose=False)
    preds = model.predict(X_val)
    mape = mean_absolute_percentage_error(y_val, preds)
    print("MAPE:", mape)
    joblib.dump(model, OUT_PATH)
    print("Model saved to", OUT_PATH)


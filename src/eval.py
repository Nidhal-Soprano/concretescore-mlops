from pathlib import Path
import json
import math
import pandas as pd
import joblib
from sklearn.metrics import mean_squared_error, mean_absolute_error, r2_score

def evaluate(model, df, features):
    y = df['strength']
    pred = model.predict(df[features])
    return {'rmse': math.sqrt(mean_squared_error(y, pred)), 'mae': mean_absolute_error(y, pred), 'r2': r2_score(y, pred)}

def main():
    artifact = joblib.load('models/model.joblib')
    model = artifact['model']
    features = artifact['features']
    train = pd.read_csv('data/processed/train.csv')
    test = pd.read_csv('data/processed/test.csv')
    metrics = {'train': evaluate(model, train, features), 'test': evaluate(model, test, features)}
    Path('reports').mkdir(exist_ok=True)
    Path('reports/metrics.json').write_text(json.dumps(metrics, indent=2), encoding='utf-8')
    print(json.dumps(metrics, indent=2))

if __name__ == '__main__':
    main()

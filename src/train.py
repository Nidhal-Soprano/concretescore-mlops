from pathlib import Path
import pandas as pd
import yaml
import joblib
from sklearn.linear_model import LinearRegression

def main():
    params = yaml.safe_load(Path('params.yaml').read_text())
    train = pd.read_csv('data/processed/train.csv')
    threshold = params['data_process']['corr_threshold']
    correlations = train.corr()['strength'].drop('strength').abs()
    features = correlations[correlations >= threshold].index.tolist()
    if not features:
        raise ValueError('No selected features')
    if params['train']['model'] != 'linear_regression':
        raise ValueError('Unsupported baseline model')
    model = LinearRegression()
    model.fit(train[features], train['strength'])
    Path('models').mkdir(exist_ok=True)
    joblib.dump({'model': model, 'features': features}, 'models/model.joblib')
    print('Model: LinearRegression')
    print('Selected features:', features)
    print('Model saved successfully')

if __name__ == '__main__':
    main()

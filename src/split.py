from pathlib import Path
import pandas as pd
import yaml
from sklearn.model_selection import train_test_split

def main():
    params = yaml.safe_load(Path('params.yaml').read_text())['split']
    df = pd.read_csv('data/processed/concrete_clean.csv')
    bins = pd.qcut(df['strength'], q=params['n_bins'], labels=False, duplicates='drop')
    train, test = train_test_split(df, test_size=params['test_size'], random_state=params['seed'], stratify=bins)
    train.to_csv('data/processed/train.csv', index=False)
    test.to_csv('data/processed/test.csv', index=False)
    print('Train rows:', len(train))
    print('Test rows:', len(test))
    print('Seed:', params['seed'])

if __name__ == '__main__':
    main()

from pathlib import Path
import pandas as pd

RAW = Path('data/raw/Concrete_Data.xls')
OUT = Path('data/processed/concrete_clean.csv')

COLUMNS = ['cement', 'slag', 'fly_ash', 'water', 'superplasticizer', 'coarse_aggregate', 'fine_aggregate', 'age', 'strength']

def main():
    df = pd.read_excel(RAW, engine='calamine')
    df.columns = COLUMNS
    before = len(df)
    df = df.apply(pd.to_numeric, errors='raise')
    df = df.dropna().drop_duplicates().reset_index(drop=True)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(OUT, index=False)
    print('Initial rows:', before)
    print('Clean rows:', len(df))
    print('Removed rows:', before-len(df))
    print('Output:', OUT)

if __name__ == '__main__':
    main()

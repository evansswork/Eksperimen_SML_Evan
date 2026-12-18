"""Deterministic preprocessing from the manual experiment."""
import argparse
from pathlib import Path
import pandas as pd
import numpy as np

def preprocess(df: pd.DataFrame) -> pd.DataFrame:
    # Validasi schema, tangani missing values dan duplikasi
    required = ['Administrative','Administrative_Duration','Informational','Informational_Duration','ProductRelated','ProductRelated_Duration','BounceRates','ExitRates','PageValues','SpecialDay','Month','OperatingSystems','Browser','Region','TrafficType','VisitorType','Weekend','Revenue']
    assert set(required).issubset(df.columns), 'Schema dataset tidak lengkap'
    clean = df[required].dropna().drop_duplicates().copy()
    # Hapus fitur yang berpotensi membawa informasi transaksi
    clean = clean.drop(columns=['PageValues'])
    for col in ['Administrative_Duration','Informational_Duration','ProductRelated_Duration']:
        assert (clean[col] >= 0).all(), f'Durasi negatif: {col}'
        clean[col] = np.log1p(clean[col])
    for col in ['BounceRates','ExitRates','SpecialDay']:
        assert clean[col].between(0,1).all(), f'Nilai di luar rentang: {col}'
    for col in ['Weekend','Revenue']:
        clean[col] = clean[col].map({'True':1,'False':0,True:1,False:0,1:1,0:0}).astype('int64')
    # Encoding dengan schema kategori tetap agar hasil otomatisasi konsisten
    categories = {
        'Month':['Jan','Feb','Mar','Apr','May','June','Jul','Aug','Sep','Oct','Nov','Dec'],
        'VisitorType':['Returning_Visitor','New_Visitor','Other'],
        'OperatingSystems':list(range(1,9)), 'Browser':list(range(1,14)),
        'Region':list(range(1,10)), 'TrafficType':list(range(1,21))
    }
    for col, values in categories.items():
        assert clean[col].isin(values).all(), f'Kategori tidak dikenali: {col}'
        clean[col] = pd.Categorical(clean[col], categories=values)
    processed = pd.get_dummies(clean, columns=list(categories), dtype='int64')
    processed = processed.drop_duplicates().reset_index(drop=True)
    target = processed.pop('Revenue')
    processed['Revenue'] = target
    assert not processed.isna().any().any()
    assert set(processed.Revenue.unique()) == {0,1}
    assert all(pd.api.types.is_numeric_dtype(processed[c]) for c in processed)
    return processed


def main():
    root = Path(__file__).resolve().parent.parent
    parser = argparse.ArgumentParser()
    parser.add_argument('--input', type=Path, default=root/'online_shoppers_raw.csv.gz')
    parser.add_argument('--output', type=Path, default=root/'preprocessing'/'online_shoppers_preprocessing.csv.gz')
    args = parser.parse_args()
    data = preprocess(pd.read_csv(args.input))
    args.output.parent.mkdir(parents=True, exist_ok=True)
    data.to_csv(args.output, index=False, compression={"method":"gzip","mtime":0})
    print(f"Saved {len(data)} rows, {len(data.columns)} columns: {args.output}")

if __name__ == '__main__':
    main()

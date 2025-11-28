import pandas as pd

def read_file(path):
    """
    CSV, Excel veya JSON dosyasını oku ve DataFrame döndür.
    """
    if path.endswith('.csv'):
        return pd.read_csv(path)
    elif path.endswith('.xlsx'):
        return pd.read_excel(path)
    elif path.endswith('.json'):
        return pd.read_json(path)
    else:
        raise ValueError("Desteklenmeyen dosya türü")

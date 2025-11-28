def to_csv(df, path):
    """DataFrame'i CSV dosyası olarak kaydet"""
    df.to_csv(path, index=False)

def to_json(df, path):
    """DataFrame'i JSON dosyası olarak kaydet"""
    df.to_json(path, orient='records', lines=True)

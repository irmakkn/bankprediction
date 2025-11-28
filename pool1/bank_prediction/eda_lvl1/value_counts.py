def cat_value_counts(df, column):
    """Kategorik değişken için frekans tablosu."""
    return df[column].value_counts()

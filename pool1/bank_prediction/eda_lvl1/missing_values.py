def missing_summary(df):
    """Sütunlardaki eksik değer sayısını döndürür"""
    return df.isnull().sum()

def fill_missing(df, column, method="mean"):
    """Eksik değerleri doldurur"""
    if method == "mean":
        df[column].fillna(df[column].mean(), inplace=True)
    elif method == "median":
        df[column].fillna(df[column].median(), inplace=True)
    elif method == "mode":
        df[column].fillna(df[column].mode()[0], inplace=True)
    return df

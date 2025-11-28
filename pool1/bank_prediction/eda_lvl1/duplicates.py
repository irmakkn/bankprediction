def check_duplicates(df):
    return df[df.duplicated()]

def remove_duplicates(df):
    return df.drop_duplicates()

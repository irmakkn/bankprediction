def convert_to_numeric(df, column):
    df[column] = pd.to_numeric(df[column], errors='coerce')
    return df

def convert_to_category(df, column):
    df[column] = df[column].astype('category')
    return df

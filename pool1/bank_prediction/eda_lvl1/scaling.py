from sklearn.preprocessing import MinMaxScaler, StandardScaler

def minmax_scale(df, column):
    scaler = MinMaxScaler()
    df[column] = scaler.fit_transform(df[[column]])
    return df

def standard_scale(df, column):
    scaler = StandardScaler()
    df[column] = scaler.fit_transform(df[[column]])
    return df

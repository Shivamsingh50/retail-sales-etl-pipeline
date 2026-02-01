import pandas as pd

def transform_data(df):
    # Remove missing values
    df.dropna(inplace=True)

    # Convert date column
    df['order_date'] = pd.to_datetime(df['order_date'])

    # Feature engineering
    df['revenue'] = df['quantity'] * df['price']

    # Remove duplicates
    df.drop_duplicates(inplace=True)

    print("Data Transformed Successfully")
    return df

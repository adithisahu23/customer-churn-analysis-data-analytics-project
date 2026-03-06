import pandas as pd

def load_data(path):
    df = pd.read_csv(path)
    return df

def clean_data(df):
    df["TotalCharges"] = pd.to_numeric(df["TotalCharges"], errors="coerce")
    df["TotalCharges"].fillna(df["TotalCharges"].median(), inplace=True)
    df["Churn"] = df["Churn"].map({"Yes":1, "No":0})
    return df

if __name__ == "__main__":
    df = load_data("../data/telco_customer_churn.csv")
    df = clean_data(df)
    print(df.head())

import pandas as pd

def churn_rate(df):
    churn = df["Churn"].value_counts(normalize=True) * 100
    return churn

def churn_by_contract(df):
    return df.groupby("Contract")["Churn"].mean().sort_values(ascending=False)

def churn_by_payment(df):
    return df.groupby("PaymentMethod")["Churn"].mean().sort_values(ascending=False)

if __name__ == "__main__":
    df = pd.read_csv("../data/telco_customer_churn.csv")
    print("Churn Rate")
    print(churn_rate(df))

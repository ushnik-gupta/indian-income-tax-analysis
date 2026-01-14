import pandas as pd

df = pd.read_csv("data/sample_income_data.csv")

def old_tax(income):
    if income <= 500000:
        return 0
    elif income <= 1000000:
        return (income - 500000) * 0.20
    else:
        return (500000 * 0.20) + ((income - 1000000) * 0.30)

def new_tax(income):
    if income <= 1200000:
        return 0
    else:
        return (income - 1200000) * 0.30

df["Old_Tax"] = df["Annual_Income"].apply(old_tax)
df["New_Tax"] = df["Annual_Income"].apply(new_tax)
df["Tax_Saved"] = df["Old_Tax"] - df["New_Tax"]

print(df)
print("\nAverage tax saved:", df["Tax_Saved"].mean())




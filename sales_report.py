import pandas as pd

def clean_sales(input_file="sales.csv"):
    df = pd.read_csv(input_file)
    df.columns = df.columns.str.strip().str.lower()
    df = df.dropna(subset=["product", "quantity", "price"])
    df["quantity"] = pd.to_numeric(df["quantity"], errors="coerce")
    df["price"] = pd.to_numeric(df["price"], errors="coerce")
    df = df.dropna()
    df["total"] = df["quantity"] * df["price"]
    return df

def make_report(df, output_file="sales_report.xlsx"):
    summary = df.groupby("product").agg(
        units_sold=("quantity", "sum"),
        revenue=("total", "sum"),
    ).reset_index().sort_values("revenue", ascending=False)

    with pd.ExcelWriter(output_file, engine="openpyxl") as writer:
        df.to_excel(writer, sheet_name="Cleaned Data", index=False)
        summary.to_excel(writer, sheet_name="Summary", index=False)

    print(f"Report saved: {output_file}")
    print(f"Total revenue: N{df['total'].sum():,.0f}")
    print(summary)

if __name__ == "__main__":
    data = clean_sales()
    make_report(data)

"""
House Hunter — Product 1, v3: Gold Coast, Brisbane, Perth, Canberra and
Melbourne in one app.

Run it with:  streamlit run app.py
(First time: pip install streamlit pandas)

Data files (keep them in the same folder as this file):
  gold-coast-sales.csv, brisbane-sales.csv, perth-sales.csv,
  canberra-sales.csv, melbourne-sales.csv
All five use the same columns: 4-bed, 2-bath, 2-car freestanding houses
up to $1,000,000, with price per square metre as the comparison that
matters across cities. Canberra covers the Greater Canberra region
(including a few NSW sales just over the border).

New in v3:
  - Canberra and Melbourne added (five cities)
  - City switcher (Gold Coast / Brisbane / Perth / Canberra / Melbourne)
  - Mortgage estimator: deposit, rate and term sliders, with an estimated
    monthly repayment on every listing
  - Cross-city comparison: median price and median $/m2 per city
"""

import pandas as pd
import streamlit as st

CITIES = {
    "Gold Coast": "gold-coast-sales.csv",
    "Brisbane": "brisbane-sales.csv",
    "Perth": "perth-sales.csv",
    "Canberra (Greater)": "canberra-sales.csv",
    "Melbourne": "melbourne-sales.csv",
}


def monthly_repayment(principal, annual_rate_pct, years):
    """Monthly repayment on a principal-and-interest loan."""
    r = annual_rate_pct / 100 / 12
    n = years * 12
    if r == 0:
        return principal / n
    return principal * r * (1 + r) ** n / ((1 + r) ** n - 1)


def load_city(city):
    df = pd.read_csv(CITIES[city])
    df["price_per_m2"] = df["price_aud"] / df["land_m2"]
    return df


st.set_page_config(page_title="House Hunter — 5 cities under $1M", layout="wide")

st.title("House Hunter")
st.write(
    "4-bed, 2-bath, 2-car freestanding houses up to $1,000,000. "
    "Compare cities by price per square metre, not just headline price."
)

# --- City switcher ---
city = st.selectbox("City", list(CITIES), index=0)
df = load_city(city)
priced = df.dropna(subset=["price_aud"])

# --- Mortgage estimator (sidebar) ---
st.sidebar.header("Mortgage estimator")
deposit_pct = st.sidebar.slider("Deposit", 10, 30, 20, step=5, format="%d%%")
rate = st.sidebar.slider("Interest rate", 5.0, 8.0, 6.6, step=0.1, format="%.1f%%")
term = st.sidebar.selectbox("Loan term (years)", [20, 25, 30], index=2)

loan_factor = 1 - deposit_pct / 100
df["est_monthly_repayment"] = df["price_aud"].apply(
    lambda p: monthly_repayment(p * loan_factor, rate, term) if pd.notna(p) else float("nan")
)
priced = df.dropna(subset=["price_aud"])

# --- Filters ---
st.sidebar.header("Filter")
max_price = st.sidebar.slider(
    "Maximum price", 600_000, 1_000_000, 1_000_000, step=10_000, format="$%d",
)
suburbs = sorted(df["suburb"].dropna().unique())
chosen = st.sidebar.multiselect("Suburbs", suburbs, default=suburbs)

view = priced[(priced["price_aud"] <= max_price) & (priced["suburb"].isin(chosen))]

# --- Headline numbers ---
c1, c2, c3, c4 = st.columns(4)
c1.metric("Sales shown", len(view))
c2.metric("Median price", f"${view['price_aud'].median():,.0f}" if len(view) else "—")
c3.metric(
    "Median $/m²",
    f"${view['price_per_m2'].median():,.0f}" if view["price_per_m2"].notna().any() else "—",
)
median_repay = view["est_monthly_repayment"].median()
c4.metric(
    "Median monthly repayment",
    f"${median_repay:,.0f}" if pd.notna(median_repay) else "—",
)
st.caption(
    f"Repayments at {deposit_pct}% deposit, {rate:.1f}% over {term} years, "
    "principal and interest, before stamp duty and other costs."
)

# --- Suburb summary ---
st.subheader(f"By suburb — {city}")
summary = (
    view.groupby("suburb")
    .agg(
        sales=("price_aud", "count"),
        median_price=("price_aud", "median"),
        median_per_m2=("price_per_m2", "median"),
    )
    .sort_values("median_price")
)
st.dataframe(summary.style.format({"median_price": "${:,.0f}", "median_per_m2": "${:,.0f}"}))

# --- Best value ---
st.subheader("Best value by $/m²")
best = view.dropna(subset=["price_per_m2"]).nsmallest(5, "price_per_m2")
st.dataframe(
    best[["address", "suburb", "sold_date", "price_aud", "land_m2", "price_per_m2", "est_monthly_repayment"]]
    .style.format({"price_aud": "${:,.0f}", "price_per_m2": "${:,.0f}", "est_monthly_repayment": "${:,.0f}"}),
    use_container_width=True,
)

# --- All sales ---
st.subheader("All sales")
st.dataframe(
    view.sort_values("price_aud")[
        ["address", "suburb", "sold_date", "price_aud", "beds", "baths", "cars", "land_m2", "price_per_m2", "est_monthly_repayment"]
    ].style.format({"price_aud": "${:,.0f}", "price_per_m2": "${:,.0f}", "est_monthly_repayment": "${:,.0f}"}),
    use_container_width=True,
)

# --- Prices withheld ---
withheld = df[df["price_aud"].isna()]
if len(withheld):
    with st.expander(f"Price withheld ({len(withheld)} sales)"):
        st.dataframe(
            withheld[["address", "suburb", "sold_date", "land_m2", "sale_type", "notes"]],
            use_container_width=True,
        )

# --- Cross-city comparison (the merge preview) ---
st.subheader("Compare cities — median $/m²")
rows = []
for name, path in CITIES.items():
    d = pd.read_csv(path)
    d["price_per_m2"] = d["price_aud"] / d["land_m2"]
    rows.append(
        {
            "City": name,
            "Sales tracked": len(d),
            "Median price": d["price_aud"].median(),
            "Median $/m²": d["price_per_m2"].median(),
            "Cheapest sale": d["price_aud"].min(),
        }
    )
compare = pd.DataFrame(rows).sort_values("Median $/m²")
st.dataframe(
    compare.style.format({"Median price": "${:,.0f}", "Median $/m²": "${:,.0f}", "Cheapest sale": "${:,.0f}"}),
    use_container_width=True,
)
st.caption("Data: sold prices from daily checks and public sale records, 2026. Not financial advice — do your own checks before buying.")

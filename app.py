import streamlit as st

# ---------------------------------
# Page Configuration
# ---------------------------------
st.set_page_config(
    page_title="Beneish M-Score Detector",
    layout="centered"
)

st.title("Earnings Manipulation Detector")
st.write("This app uses the Beneish M-Score model to identify possible earnings manipulation.")

st.divider()

# ---------------------------------
# Current Year Inputs
# ---------------------------------
st.header("Current Year Financial Data")

sales_cy = st.number_input("Sales (Current Year)", min_value=0.01)
receivables_cy = st.number_input("Receivables (Current Year)", min_value=0.01)
gross_profit_cy = st.number_input("Gross Profit (Current Year)", min_value=0.01)
total_assets_cy = st.number_input("Total Assets (Current Year)", min_value=0.01)
ppe_cy = st.number_input("Property, Plant & Equipment (Current Year)", min_value=0.01)
depreciation_cy = st.number_input("Depreciation (Current Year)", min_value=0.01)
sga_cy = st.number_input("SG&A Expense (Current Year)", min_value=0.01)
total_debt_cy = st.number_input("Total Debt (Current Year)", min_value=0.01)
net_income = st.number_input("Net Income (Current Year)")
cash_flow_ops = st.number_input("Cash Flow from Operations")

st.divider()

# ---------------------------------
# Previous Year Inputs
# ---------------------------------
st.header("Previous Year Financial Data")

sales_py = st.number_input("Sales (Previous Year)", min_value=0.01)
receivables_py = st.number_input("Receivables (Previous Year)", min_value=0.01)
gross_profit_py = st.number_input("Gross Profit (Previous Year)", min_value=0.01)
total_assets_py = st.number_input("Total Assets (Previous Year)", min_value=0.01)
ppe_py = st.number_input("Property, Plant & Equipment (Previous Year)", min_value=0.01)
depreciation_py = st.number_input("Depreciation (Previous Year)", min_value=0.01)
sga_py = st.number_input("SG&A Expense (Previous Year)", min_value=0.01)
total_debt_py = st.number_input("Total Debt (Previous Year)", min_value=0.01)

st.divider()

# ---------------------------------
# Beneish M-Score Function
# ---------------------------------
def calculate_beneish_m_score(data):
    DSRI = (data["receivables_cy"] / data["sales_cy"]) / (data["receivables_py"] / data["sales_py"])
    GMI = (data["gross_profit_py"] / data["sales_py"]) / (data["gross_profit_cy"] / data["sales_cy"])
    AQI = (1 - (data["ppe_cy"] / data["total_assets_cy"])) / \
          (1 - (data["ppe_py"] / data["total_assets_py"]))
    SGI = data["sales_cy"] / data["sales_py"]
    DEPI = (data["depreciation_py"] / (data["depreciation_py"] + data["ppe_py"])) / \
           (data["depreciation_cy"] / (data["depreciation_cy"] + data["ppe_cy"]))
    SGAI = (data["sga_cy"] / data["sales_cy"]) / (data["sga_py"] / data["sales_py"])
    LVGI = (data["total_debt_cy"] / data["total_assets_cy"]) / \
           (data["total_debt_py"] / data["total_assets_py"])
    TATA = (data["net_income"] - data["cash_flow_ops"]) / data["total_assets_cy"]

    m_score = (
        -4.84
        + 0.92 * DSRI
        + 0.528 * GMI
        + 0.404 * AQI
        + 0.892 * SGI
        + 0.115 * DEPI
        - 0.172 * SGAI
        + 4.679 * TATA
        - 0.327 * LVGI
    )

    return m_score

# ---------------------------------
# Button and Output
# ---------------------------------
if st.button("Calculate Beneish M-Score"):
    data = {
        "sales_cy": sales_cy,
        "receivables_cy": receivables_cy,
        "gross_profit_cy": gross_profit_cy,
        "total_assets_cy": total_assets_cy,
        "ppe_cy": ppe_cy,
        "depreciation_cy": depreciation_cy,
        "sga_cy": sga_cy,
        "total_debt_cy": total_debt_cy,
        "net_income": net_income,
        "cash_flow_ops": cash_flow_ops,
        "sales_py": sales_py,
        "receivables_py": receivables_py,
        "gross_profit_py": gross_profit_py,
        "total_assets_py": total_assets_py,
        "ppe_py": ppe_py,
        "depreciation_py": depreciation_py,
        "sga_py": sga_py,
        "total_debt_py": total_debt_py
    }

    score = calculate_beneish_m_score(data)

    st.subheader("Result")
    st.write("Beneish M-Score:", round(score, 2))

    if score > -1.78:
        st.error("⚠️ High probability of earnings manipulation")
    else:
        st.success("✅ Low probability of earnings manipulation")

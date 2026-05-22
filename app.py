"""
Personal Budget Tracker  —  built with Streamlit
"""

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from datetime import date, datetime
import os
import io

# ── Config ────────────────────────────────────────────────────────────────────
CSV_FILE = os.path.join(os.path.dirname(__file__), "transactions.csv")

CATEGORIES = [
    "Salary",
    "Food & Dining",
    "Transport",
    "Shopping",
    "Utilities",
    "Healthcare",
    "Entertainment",
    "Other",
]

CAT_ICONS = {
    "Salary":         "💼",
    "Food & Dining":  "🍽️",
    "Transport":      "🚗",
    "Shopping":       "🛍️",
    "Utilities":      "💡",
    "Healthcare":     "🏥",
    "Entertainment":  "🎬",
    "Other":          "📦",
}

CAT_COLORS = {
    "Salary":         "#2ecc71",
    "Food & Dining":  "#e74c3c",
    "Transport":      "#3498db",
    "Shopping":       "#9b59b6",
    "Utilities":      "#f39c12",
    "Healthcare":     "#1abc9c",
    "Entertainment":  "#e67e22",
    "Other":          "#95a5a6",
}

st.set_page_config(
    page_title="Budget Tracker",
    page_icon="💰",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ── Custom CSS ────────────────────────────────────────────────────────────────
st.markdown("""
<style>
/* ── Base ── */
[data-testid="stAppViewContainer"] {
    background: #0f172a;
}
[data-testid="stHeader"] { background: transparent; }

/* ── Typography ── */
h1, h2, h3, .stMarkdown p {
    color: #f1f5f9;
    font-family: 'Segoe UI', sans-serif;
}

/* ── Metric cards ── */
[data-testid="metric-container"] {
    background: #1e293b;
    border: 1px solid #334155;
    border-radius: 16px;
    padding: 20px 24px;
    box-shadow: 0 4px 24px rgba(0,0,0,0.3);
}
[data-testid="metric-container"] [data-testid="stMetricLabel"] {
    font-size: 0.85rem;
    color: #94a3b8;
    font-weight: 600;
    letter-spacing: 0.05em;
    text-transform: uppercase;
}
[data-testid="metric-container"] [data-testid="stMetricValue"] {
    font-size: 1.9rem;
    font-weight: 700;
    color: #f1f5f9;
}

/* ── Form card ── */
.form-card {
    background: #1e293b;
    border: 1px solid #334155;
    border-radius: 16px;
    padding: 24px 28px 28px 28px;
    margin-bottom: 24px;
}

/* ── Section titles ── */
.section-title {
    font-size: 1.1rem;
    font-weight: 700;
    color: #94a3b8;
    text-transform: uppercase;
    letter-spacing: 0.08em;
    margin-bottom: 12px;
    display: flex;
    align-items: center;
    gap: 8px;
}

/* ── Inputs ── */
[data-testid="stTextInput"] input,
[data-testid="stNumberInput"] input,
[data-testid="stSelectbox"] div[data-baseweb="select"] {
    background: #0f172a !important;
    border: 1px solid #475569 !important;
    border-radius: 10px !important;
    color: #f1f5f9 !important;
}
[data-testid="stTextInput"] label,
[data-testid="stNumberInput"] label,
[data-testid="stSelectbox"] label,
[data-testid="stRadio"] label {
    color: #94a3b8 !important;
    font-size: 0.88rem !important;
    font-weight: 600 !important;
}

/* ── Buttons ── */
[data-testid="stFormSubmitButton"] > button,
.stButton > button {
    background: linear-gradient(135deg, #6366f1, #8b5cf6) !important;
    color: white !important;
    border: none !important;
    border-radius: 10px !important;
    padding: 10px 28px !important;
    font-weight: 700 !important;
    font-size: 1rem !important;
    transition: all 0.2s !important;
    width: 100% !important;
}
[data-testid="stFormSubmitButton"] > button:hover,
.stButton > button:hover {
    opacity: 0.85 !important;
    transform: translateY(-1px) !important;
}

/* ── Delete button ── */
.del-btn > button {
    background: linear-gradient(135deg, #ef4444, #dc2626) !important;
    padding: 4px 14px !important;
    font-size: 0.8rem !important;
    width: auto !important;
}

/* ── Dataframe ── */
[data-testid="stDataFrame"] {
    border-radius: 12px;
    overflow: hidden;
    border: 1px solid #334155;
}

/* ── Radio ── */
[data-testid="stRadio"] > div {
    flex-direction: row;
    gap: 24px;
}

/* ── Divider ── */
hr { border-color: #334155 !important; }

/* ── Download btn ── */
[data-testid="stDownloadButton"] > button {
    background: linear-gradient(135deg, #0ea5e9, #0284c7) !important;
}

/* ── Success / Error ── */
[data-testid="stAlert"] {
    border-radius: 12px;
}

/* ── Badge ── */
.badge-income  { background:#166534; color:#4ade80; padding:3px 10px;
                 border-radius:20px; font-size:0.8rem; font-weight:700; }
.badge-expense { background:#7f1d1d; color:#f87171; padding:3px 10px;
                 border-radius:20px; font-size:0.8rem; font-weight:700; }
</style>
""", unsafe_allow_html=True)


# ── Data helpers ──────────────────────────────────────────────────────────────
def load_data() -> pd.DataFrame:
    if os.path.exists(CSV_FILE):
        try:
            df = pd.read_csv(CSV_FILE, parse_dates=["Date"])
            return df
        except Exception:
            pass
    return pd.DataFrame(columns=["Date", "Description", "Amount", "Category", "Type"])


def save_data(df: pd.DataFrame):
    df.to_csv(CSV_FILE, index=False)


def format_inr(amount: float) -> str:
    """Format number as Indian Rupees with commas."""
    return f"₹{amount:,.2f}"


# ── Load data ─────────────────────────────────────────────────────────────────
if "df" not in st.session_state:
    st.session_state.df = load_data()

df: pd.DataFrame = st.session_state.df

# ── Header ────────────────────────────────────────────────────────────────────
col_logo, col_title, col_dl = st.columns([0.08, 0.72, 0.20])
with col_logo:
    st.markdown("<h1 style='font-size:2.6rem;margin:0;padding:0;'>💰</h1>",
                unsafe_allow_html=True)
with col_title:
    st.markdown(
        "<h1 style='margin:0;padding:0;font-size:2rem;background:linear-gradient("
        "135deg,#6366f1,#a78bfa);-webkit-background-clip:text;"
        "-webkit-text-fill-color:transparent;'>My Budget Tracker</h1>"
        "<p style='color:#64748b;margin:0;font-size:0.9rem;'>"
        "Track every rupee · Stay in control</p>",
        unsafe_allow_html=True,
    )
with col_dl:
    if not df.empty:
        buf = io.BytesIO()
        with pd.ExcelWriter(buf, engine="openpyxl") as w:
            df.to_excel(w, index=False, sheet_name="Transactions")
        st.download_button(
            "⬇ Export Excel",
            data=buf.getvalue(),
            file_name=f"budget_{date.today()}.xlsx",
            mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        )

st.markdown("---")

# ── Summary cards ─────────────────────────────────────────────────────────────
total_income   = df[df["Type"] == "Income"]["Amount"].sum()
total_expenses = df[df["Type"] == "Expense"]["Amount"].sum()
balance        = total_income - total_expenses
tx_count       = len(df)

c1, c2, c3, c4 = st.columns(4)
c1.metric("💵  Total Income",    format_inr(total_income),
          delta=f"{df[df['Type']=='Income'].shape[0]} transactions")
c2.metric("💸  Total Expenses",  format_inr(total_expenses),
          delta=f"{df[df['Type']=='Expense'].shape[0]} transactions",
          delta_color="inverse")
c3.metric("🏦  Current Balance", format_inr(balance),
          delta="Surplus" if balance >= 0 else "Deficit",
          delta_color="normal" if balance >= 0 else "inverse")
c4.metric("📋  Total Entries",   str(tx_count), delta="all time")

st.markdown("<br>", unsafe_allow_html=True)

# ── Layout: form left | charts right ─────────────────────────────────────────
left, right = st.columns([0.42, 0.58], gap="large")

# ─── LEFT: Add Transaction ────────────────────────────────────────────────────
with left:
    st.markdown('<div class="form-card">', unsafe_allow_html=True)
    st.markdown('<p class="section-title">➕ &nbsp;Add Transaction</p>',
                unsafe_allow_html=True)

    with st.form("add_form", clear_on_submit=True):
        desc = st.text_input("Description",
                             placeholder="e.g. Grocery shopping, Monthly salary…")

        col_a, col_b = st.columns(2)
        with col_a:
            amount = st.number_input("Amount (₹)", min_value=0.01,
                                     step=100.0, format="%.2f")
        with col_b:
            tx_date = st.date_input("Date", value=date.today())

        category = st.selectbox(
            "Category",
            options=CATEGORIES,
            format_func=lambda c: f"{CAT_ICONS.get(c, '')}  {c}",
        )

        tx_type = st.radio("Type", ["Income", "Expense"], horizontal=True)

        submitted = st.form_submit_button("✅  Add Transaction")

    if submitted:
        if not desc.strip():
            st.error("Please enter a description.")
        elif amount <= 0:
            st.error("Amount must be greater than zero.")
        else:
            new_row = {
                "Date":        pd.Timestamp(tx_date),
                "Description": desc.strip(),
                "Amount":      round(amount, 2),
                "Category":    category,
                "Type":        tx_type,
            }
            st.session_state.df = pd.concat(
                [st.session_state.df, pd.DataFrame([new_row])],
                ignore_index=True,
            )
            save_data(st.session_state.df)
            df = st.session_state.df
            st.success(
                f"{'🟢' if tx_type == 'Income' else '🔴'}  "
                f"Added **{desc}** — {format_inr(amount)} ({tx_type})"
            )
            st.rerun()

    st.markdown('</div>', unsafe_allow_html=True)

    # ── Savings rate ──────────────────────────────────────────────────────────
    if total_income > 0:
        rate = max(0.0, (balance / total_income) * 100)
        color = "#22c55e" if rate >= 30 else "#f59e0b" if rate >= 10 else "#ef4444"
        label = "🟢 Great saving!" if rate >= 30 else "🟡 Could save more" if rate >= 10 else "🔴 Spending too much"
        st.markdown(
            f"<p style='color:#94a3b8;font-size:0.85rem;font-weight:600;margin-bottom:6px;'>"
            f"SAVINGS RATE  ·  {label}</p>",
            unsafe_allow_html=True,
        )
        st.markdown(
            f"<div style='background:#1e293b;border-radius:10px;height:14px;"
            f"border:1px solid #334155;overflow:hidden;'>"
            f"<div style='width:{min(rate,100):.1f}%;height:100%;"
            f"background:{color};border-radius:10px;transition:width 0.5s;'></div></div>"
            f"<p style='color:{color};font-size:1rem;font-weight:700;margin-top:6px;'>"
            f"{rate:.1f}% of income saved</p>",
            unsafe_allow_html=True,
        )

# ─── RIGHT: Charts ────────────────────────────────────────────────────────────
with right:
    expenses_df = df[df["Type"] == "Expense"]

    if expenses_df.empty:
        st.markdown(
            "<div style='background:#1e293b;border:1px dashed #334155;border-radius:16px;"
            "padding:60px;text-align:center;'>"
            "<p style='font-size:2.5rem;margin:0;'>📊</p>"
            "<p style='color:#475569;font-size:1rem;margin-top:8px;'>"
            "Add your first expense to see spending charts</p></div>",
            unsafe_allow_html=True,
        )
    else:
        tab1, tab2 = st.tabs(["🥧  Spending by Category", "📈  Income vs Expenses"])

        with tab1:
            cat_summary = (
                expenses_df.groupby("Category")["Amount"]
                .sum()
                .reset_index()
                .sort_values("Amount", ascending=False)
            )
            cat_summary["Icon"] = cat_summary["Category"].map(CAT_ICONS)
            cat_summary["Label"] = cat_summary["Icon"] + " " + cat_summary["Category"]
            cat_summary["Color"] = cat_summary["Category"].map(CAT_COLORS)

            fig_pie = go.Figure(
                go.Pie(
                    labels=cat_summary["Label"],
                    values=cat_summary["Amount"],
                    hole=0.52,
                    marker=dict(
                        colors=cat_summary["Color"].tolist(),
                        line=dict(color="#0f172a", width=2),
                    ),
                    textinfo="label+percent",
                    textfont=dict(size=12, color="#f1f5f9"),
                    hovertemplate="<b>%{label}</b><br>₹%{value:,.2f}<br>%{percent}<extra></extra>",
                )
            )
            fig_pie.add_annotation(
                text=f"<b>{format_inr(total_expenses)}</b><br><span style='font-size:10px'>Total Spent</span>",
                x=0.5, y=0.5, showarrow=False,
                font=dict(size=14, color="#f1f5f9"),
                xref="paper", yref="paper",
            )
            fig_pie.update_layout(
                paper_bgcolor="rgba(0,0,0,0)",
                plot_bgcolor="rgba(0,0,0,0)",
                showlegend=True,
                legend=dict(font=dict(color="#94a3b8", size=11),
                            bgcolor="rgba(0,0,0,0)"),
                margin=dict(t=10, b=10, l=10, r=10),
                height=340,
            )
            st.plotly_chart(fig_pie, use_container_width=True)

            # Category bar breakdown
            fig_bar = px.bar(
                cat_summary,
                x="Amount", y="Label",
                orientation="h",
                color="Category",
                color_discrete_map={
                    r["Category"]: r["Color"] for _, r in cat_summary.iterrows()
                },
                text=cat_summary["Amount"].apply(lambda x: f"₹{x:,.0f}"),
            )
            fig_bar.update_traces(textposition="outside",
                                  textfont=dict(color="#f1f5f9", size=11))
            fig_bar.update_layout(
                paper_bgcolor="rgba(0,0,0,0)",
                plot_bgcolor="rgba(0,0,0,0)",
                showlegend=False,
                xaxis=dict(showgrid=False, zeroline=False,
                           tickfont=dict(color="#64748b")),
                yaxis=dict(showgrid=False, tickfont=dict(color="#94a3b8")),
                margin=dict(t=10, b=10, l=10, r=60),
                height=40 * len(cat_summary) + 40,
            )
            st.plotly_chart(fig_bar, use_container_width=True)

        with tab2:
            if not df.empty:
                df["Month"] = df["Date"].dt.to_period("M").astype(str)
                monthly = (
                    df.groupby(["Month", "Type"])["Amount"]
                    .sum()
                    .reset_index()
                    .pivot(index="Month", columns="Type", values="Amount")
                    .fillna(0)
                    .reset_index()
                    .sort_values("Month")
                )
                if "Income" not in monthly.columns:
                    monthly["Income"] = 0
                if "Expense" not in monthly.columns:
                    monthly["Expense"] = 0

                fig_line = go.Figure()
                fig_line.add_bar(
                    x=monthly["Month"], y=monthly["Income"],
                    name="Income", marker_color="#22c55e",
                    hovertemplate="₹%{y:,.0f}<extra>Income</extra>",
                )
                fig_line.add_bar(
                    x=monthly["Month"], y=monthly["Expense"],
                    name="Expenses", marker_color="#ef4444",
                    hovertemplate="₹%{y:,.0f}<extra>Expenses</extra>",
                )
                fig_line.update_layout(
                    barmode="group",
                    paper_bgcolor="rgba(0,0,0,0)",
                    plot_bgcolor="rgba(0,0,0,0)",
                    legend=dict(font=dict(color="#94a3b8"),
                                bgcolor="rgba(0,0,0,0)"),
                    xaxis=dict(tickfont=dict(color="#64748b"),
                               showgrid=False),
                    yaxis=dict(tickfont=dict(color="#64748b"),
                               gridcolor="#1e293b"),
                    margin=dict(t=10, b=10),
                    height=340,
                )
                st.plotly_chart(fig_line, use_container_width=True)

st.markdown("---")

# ── Transactions table ────────────────────────────────────────────────────────
st.markdown('<p class="section-title">📋 &nbsp;All Transactions</p>',
            unsafe_allow_html=True)

# Filters
fc1, fc2, fc3, fc4 = st.columns([2, 2, 2, 1])
with fc1:
    filter_type = st.selectbox("Filter by type",
                               ["All", "Income", "Expense"], key="ftype")
with fc2:
    filter_cat = st.selectbox("Filter by category",
                              ["All"] + CATEGORIES, key="fcat")
with fc3:
    search = st.text_input("Search description", placeholder="Type to search…",
                           key="fsearch")
with fc4:
    sort_order = st.selectbox("Sort", ["Newest first", "Oldest first",
                                       "Highest amount", "Lowest amount"],
                              key="fsort")

# Apply filters
view = df.copy()
if filter_type != "All":
    view = view[view["Type"] == filter_type]
if filter_cat != "All":
    view = view[view["Category"] == filter_cat]
if search:
    view = view[view["Description"].str.contains(search, case=False, na=False)]

sort_map = {
    "Newest first":   ("Date", False),
    "Oldest first":   ("Date", True),
    "Highest amount": ("Amount", False),
    "Lowest amount":  ("Amount", True),
}
sort_col, sort_asc = sort_map[sort_order]
if not view.empty:
    view = view.sort_values(sort_col, ascending=sort_asc)

if view.empty:
    st.info("No transactions match your filters. Try adding one above or change the filters.")
else:
    # Display with coloured Type column
    display = view.copy()
    display["Date"] = display["Date"].dt.strftime("%d %b %Y")
    display["Amount"] = display["Amount"].apply(lambda x: f"₹{x:,.2f}")
    display["Category"] = display.apply(
        lambda r: f"{CAT_ICONS.get(r['Category'], '')} {r['Category']}", axis=1
    )
    display["Type"] = display["Type"].apply(
        lambda t: "🟢 Income" if t == "Income" else "🔴 Expense"
    )
    display = display[["Date", "Description", "Category", "Amount", "Type"]]

    st.dataframe(
        display,
        use_container_width=True,
        height=min(400, 42 * (len(display) + 2)),
        hide_index=True,
    )
    st.caption(f"Showing {len(view)} of {len(df)} transactions")

# ── Delete section ────────────────────────────────────────────────────────────
if not df.empty:
    with st.expander("🗑️  Delete a transaction"):
        st.caption("Select the transaction you want to remove:")
        delete_options = [
            f"{i}  ·  {row['Date'].strftime('%d %b %Y') if pd.notna(row['Date']) else '?'}  ·  "
            f"{row['Description']}  ·  ₹{row['Amount']:,.2f}  ({row['Type']})"
            for i, (_, row) in enumerate(df.iterrows())
        ]
        to_delete = st.selectbox("Select transaction", delete_options, key="del_sel")
        idx = int(to_delete.split("·")[0].strip())

        dc1, dc2 = st.columns([1, 4])
        with dc1:
            if st.button("🗑️  Delete this", key="del_btn"):
                st.session_state.df = df.drop(df.index[idx]).reset_index(drop=True)
                save_data(st.session_state.df)
                st.success("Transaction deleted.")
                st.rerun()

# ── Footer ────────────────────────────────────────────────────────────────────
st.markdown("<br><br>", unsafe_allow_html=True)
st.markdown(
    "<p style='text-align:center;color:#334155;font-size:0.8rem;'>"
    "💰 Budget Tracker  ·  Data saved locally to transactions.csv  ·  "
    f"Last updated {datetime.now().strftime('%d %b %Y, %H:%M')}</p>",
    unsafe_allow_html=True,
)

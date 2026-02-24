"""
🏆 Sales Analytics Dashboard
A premium interactive dashboard built with Streamlit, Pandas & Plotly.
"""
import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime

# ─────────────────────────────────────────────
# Page Config
# ─────────────────────────────────────────────
st.set_page_config(
    page_title="Sales Analytics Dashboard",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ─────────────────────────────────────────────
# Custom CSS — premium light theme
# ─────────────────────────────────────────────
st.markdown("""
<style>
    /* --- Import Google Font --- */
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap');

    /* --- Root variables --- */
    :root {
        --bg-white: #ffffff;
        --bg-subtle: #f8fafc;
        --text-primary: #0f172a;
        --text-secondary: #64748b;
        --accent-blue: #3b82f6;
        --accent-purple: #8b5cf6;
        --accent-emerald: #10b981;
        --accent-amber: #f59e0b;
        --accent-rose: #f43f5e;
        --gradient-1: linear-gradient(135deg, #3b82f6 0%, #8b5cf6 100%);
        --gradient-2: linear-gradient(135deg, #10b981 0%, #06b6d4 100%);
        --gradient-3: linear-gradient(135deg, #f59e0b 0%, #f97316 100%);
        --gradient-4: linear-gradient(135deg, #f43f5e 0%, #ec4899 100%);
        --border-color: #e2e8f0;
        --shadow: 0 4px 12px rgba(0,0,0,0.05);
    }

    /* --- Global --- */
    .stApp {
        font-family: 'Inter', sans-serif !important;
        background-color: var(--bg-subtle) !important;
    }

    /* --- Sidebar --- */
    section[data-testid="stSidebar"] {
        background-color: #fff !important;
        border-right: 1px solid var(--border-color) !important;
    }

    /* --- KPI Metric Cards --- */
    .kpi-card {
        border-radius: 16px;
        padding: 24px 28px;
        color: #fff;
        position: relative;
        overflow: hidden;
        box-shadow: 0 10px 15px -3px rgba(0, 0, 0, 0.1);
        transition: transform 0.25s ease;
    }
    .kpi-card:hover {
        transform: translateY(-4px);
    }
    .kpi-card .kpi-label {
        font-size: 0.8rem;
        font-weight: 500;
        text-transform: uppercase;
        letter-spacing: 1.2px;
        opacity: 0.9;
        margin-bottom: 6px;
    }
    .kpi-card .kpi-value {
        font-size: 2rem;
        font-weight: 800;
        line-height: 1.1;
        margin-bottom: 4px;
    }
    .kpi-card .kpi-sub {
        font-size: 0.78rem;
        opacity: 0.8;
    }
    .kpi-gradient-1 { background: var(--gradient-1); }
    .kpi-gradient-2 { background: var(--gradient-2); }
    .kpi-gradient-3 { background: var(--gradient-3); }
    .kpi-gradient-4 { background: var(--gradient-4); }

    /* --- Section headers --- */
    .section-header {
        font-size: 1.15rem;
        font-weight: 700;
        color: var(--text-primary);
        margin: 32px 0 12px 0;
        display: flex;
        align-items: center;
        gap: 8px;
    }

    /* --- Chart containers --- */
    .chart-container {
        background: #fff;
        border: 1px solid var(--border-color);
        border-radius: 16px;
        padding: 20px;
        box-shadow: var(--shadow);
    }

    /* --- Hide Streamlit branding --- */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}

    /* --- Divider --- */
    .premium-divider {
        height: 1px;
        background: var(--border-color);
        margin: 28px 0;
        border: none;
    }
</style>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────────
# Load Data
# ─────────────────────────────────────────────
@st.cache_data
def load_data():
    df = pd.read_csv("data/sales_data.csv", parse_dates=["Date"])
    df["Month"] = df["Date"].dt.to_period("M").astype(str)
    df["Year"] = df["Date"].dt.year
    df["Quarter"] = df["Date"].dt.quarter
    return df

df = load_data()

# ─────────────────────────────────────────────
# Sidebar Filters
# ─────────────────────────────────────────────
with st.sidebar:
    st.markdown("<h2 style='color:#0f172a;'>📊 Sales Filters</h2>", unsafe_allow_html=True)
    st.markdown("---")

    st.markdown("### 📅 Date Range")
    min_date = df["Date"].min().date()
    max_date = df["Date"].max().date()
    date_range = st.date_input(
        "Select range",
        value=(min_date, max_date),
        min_value=min_date,
        max_value=max_date,
    )

    st.markdown("### 🏷️ Category")
    all_categories = sorted(df["Category"].unique())
    selected_categories = st.multiselect(
        "Filter by category",
        options=all_categories,
        default=all_categories,
    )

    st.markdown("### 🌍 Region")
    all_regions = sorted(df["Region"].unique())
    selected_regions = st.multiselect(
        "Filter by region",
        options=all_regions,
        default=all_regions,
    )

    st.markdown("---")
    st.markdown(
        "<p style='text-align:center; opacity:0.5; font-size:0.75rem;'>"
        "Light Mode Dashboard</p>",
        unsafe_allow_html=True,
    )

# ─────────────────────────────────────────────
# Apply Filters
# ─────────────────────────────────────────────
if len(date_range) == 2:
    start_date, end_date = date_range
else:
    start_date, end_date = min_date, max_date

mask = (
    (df["Date"].dt.date >= start_date)
    & (df["Date"].dt.date <= end_date)
    & (df["Category"].isin(selected_categories))
    & (df["Region"].isin(selected_regions))
)
filtered = df[mask].copy()

# ─────────────────────────────────────────────
# Color palette for charts
# ─────────────────────────────────────────────
PLOTLY_COLORS = [
    "#3b82f6", "#8b5cf6", "#10b981", "#06b6d4",
    "#f59e0b", "#f43f5e", "#ec4899", "#6366f1",
    "#14b8a6", "#f97316",
]

CHART_LAYOUT = dict(
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="rgba(0,0,0,0)",
    font=dict(family="Inter, sans-serif", color="#334155", size=12),
    margin=dict(l=40, r=20, t=40, b=40),
    xaxis=dict(gridcolor="#f1f5f9", zerolinecolor="#e2e8f0"),
    yaxis=dict(gridcolor="#f1f5f9", zerolinecolor="#e2e8f0"),
    hoverlabel=dict(bgcolor="#ffffff", font_size=13, font_family="Inter", font_color="#0f172a"),
    legend=dict(bgcolor="rgba(0,0,0,0)", font=dict(size=11, color="#334155")),
)

# ─────────────────────────────────────────────
# Header
# ─────────────────────────────────────────────
st.markdown(
    "<h1 style='text-align:center; background: linear-gradient(90deg, #2563eb, #7c3aed, #db2777); "
    "-webkit-background-clip: text; -webkit-text-fill-color: transparent; "
    "font-size: 2.4rem; font-weight: 800; margin-bottom: 4px;'>"
    "Sales Analytics Dashboard</h1>",
    unsafe_allow_html=True,
)
st.markdown(
    f"<p style='text-align:center; color:#64748b; font-size:1.0rem; margin-bottom:8px;'>"
    f"📅 {start_date.strftime('%b %d, %Y')} — {end_date.strftime('%b %d, %Y')} &nbsp;|&nbsp; "
    f"📦 {len(filtered):,} orders</p>",
    unsafe_allow_html=True,
)
st.markdown('<div class="premium-divider"></div>', unsafe_allow_html=True)

# ─────────────────────────────────────────────
# KPI Cards
# ─────────────────────────────────────────────
if filtered.empty:
    st.warning("No data matches the current filters. Please adjust.")
    st.stop()

total_revenue = filtered["Revenue"].sum()
total_orders = len(filtered)
avg_order_value = filtered["Revenue"].mean()
top_product = filtered.groupby("Product")["Revenue"].sum().idxmax()
top_product_rev = filtered.groupby("Product")["Revenue"].sum().max()

k1, k2, k3, k4 = st.columns(4)

with k1:
    st.markdown(f"""
    <div class="kpi-card kpi-gradient-1">
        <div class="kpi-label">Total Revenue</div>
        <div class="kpi-value">${total_revenue:,.0f}</div>
        <div class="kpi-sub">across all filtered data</div>
    </div>""", unsafe_allow_html=True)

with k2:
    st.markdown(f"""
    <div class="kpi-card kpi-gradient-2">
        <div class="kpi-label">Total Orders</div>
        <div class="kpi-value">{total_orders:,}</div>
        <div class="kpi-sub">{filtered['Category'].nunique()} categories</div>
    </div>""", unsafe_allow_html=True)

with k3:
    st.markdown(f"""
    <div class="kpi-card kpi-gradient-3">
        <div class="kpi-label">Avg Order Value</div>
        <div class="kpi-value">${avg_order_value:,.2f}</div>
        <div class="kpi-sub">per transaction</div>
    </div>""", unsafe_allow_html=True)

with k4:
    st.markdown(f"""
    <div class="kpi-card kpi-gradient-4">
        <div class="kpi-label">Top Product</div>
        <div class="kpi-value" style="font-size:1.3rem;">{top_product}</div>
        <div class="kpi-sub">${top_product_rev:,.0f} revenue</div>
    </div>""", unsafe_allow_html=True)

st.markdown('<div class="premium-divider"></div>', unsafe_allow_html=True)

# ─────────────────────────────────────────────
# 1. Monthly Revenue Trend
# ─────────────────────────────────────────────
st.markdown('<div class="section-header">📈 Monthly Revenue Trend</div>', unsafe_allow_html=True)

monthly = (
    filtered.groupby("Month")["Revenue"]
    .sum()
    .reset_index()
    .sort_values("Month")
)

fig_trend = go.Figure()
fig_trend.add_trace(go.Scatter(
    x=monthly["Month"],
    y=monthly["Revenue"],
    mode="lines+markers",
    line=dict(color="#3b82f6", width=3, shape="spline"),
    marker=dict(size=6, color="#8b5cf6", line=dict(width=2, color="#3b82f6")),
    fill="tozeroy",
    fillcolor="rgba(59, 130, 246, 0.08)",
    hovertemplate="<b>%{x}</b><br>Revenue: $%{y:,.0f}<extra></extra>",
))
fig_trend.update_layout(
    **CHART_LAYOUT,
    height=380,
    xaxis_title="Month",
    yaxis_title="Revenue ($)",
    showlegend=False,
)
st.plotly_chart(fig_trend, use_container_width=True)

# ─────────────────────────────────────────────
# 2. Top 10 Products + Region Donut (side by side)
# ─────────────────────────────────────────────
st.markdown('<div class="premium-divider"></div>', unsafe_allow_html=True)

col_left, col_right = st.columns([3, 2])

# --- Top 10 Products ---
with col_left:
    st.markdown('<div class="section-header">🏆 Top 10 Products by Revenue</div>', unsafe_allow_html=True)

    top_products = (
        filtered.groupby("Product")["Revenue"]
        .sum()
        .nlargest(10)
        .sort_values()
        .reset_index()
    )

    fig_products = go.Figure(go.Bar(
        x=top_products["Revenue"],
        y=top_products["Product"],
        orientation="h",
        marker=dict(
            color=top_products["Revenue"],
            colorscale=[[0, "#3b82f6"], [0.5, "#8b5cf6"], [1, "#f43f5e"]],
            cornerradius=6,
        ),
        hovertemplate="<b>%{y}</b><br>Revenue: $%{x:,.0f}<extra></extra>",
    ))
    fig_products.update_layout(
        **CHART_LAYOUT,
        height=420,
        xaxis_title="Revenue ($)",
        yaxis_title="",
        showlegend=False,
    )
    st.plotly_chart(fig_products, use_container_width=True)

# --- Region Donut ---
with col_right:
    st.markdown('<div class="section-header">🌍 Revenue by Region</div>', unsafe_allow_html=True)

    region_rev = (
        filtered.groupby("Region")["Revenue"]
        .sum()
        .reset_index()
        .sort_values("Revenue", ascending=False)
    )

    fig_donut = go.Figure(go.Pie(
        labels=region_rev["Region"],
        values=region_rev["Revenue"],
        hole=0.55,
        marker=dict(colors=PLOTLY_COLORS[:len(region_rev)]),
        textinfo="label+percent",
        textfont=dict(size=12, color="#334155"),
        hovertemplate="<b>%{label}</b><br>Revenue: $%{value:,.0f}<br>Share: %{percent}<extra></extra>",
    ))
    fig_donut.update_layout(
        **CHART_LAYOUT,
        height=420,
        showlegend=False,
        annotations=[dict(
            text=f"<b>${region_rev['Revenue'].sum()/1e6:.1f}M</b>",
            x=0.5, y=0.5, font_size=18, font_color="#0f172a",
            showarrow=False,
        )],
    )
    st.plotly_chart(fig_donut, use_container_width=True)

# ─────────────────────────────────────────────
# 3. Region-wise Sales Breakdown (grouped bar)
# ─────────────────────────────────────────────
st.markdown('<div class="premium-divider"></div>', unsafe_allow_html=True)
st.markdown('<div class="section-header">🗺️ Region × Category Sales Breakdown</div>', unsafe_allow_html=True)

region_cat = (
    filtered.groupby(["Region", "Category"])["Revenue"]
    .sum()
    .reset_index()
)

fig_region_bar = px.bar(
    region_cat,
    x="Region",
    y="Revenue",
    color="Category",
    barmode="group",
    color_discrete_sequence=PLOTLY_COLORS,
    hover_data={"Revenue": ":$,.0f"},
)
fig_region_bar.update_layout(
    **CHART_LAYOUT,
    height=420,
    xaxis_title="Region",
    yaxis_title="Revenue ($)",
    legend_title_text="Category",
)
fig_region_bar.update_traces(
    marker_cornerradius=5,
    hovertemplate="<b>%{x}</b> — %{data.name}<br>Revenue: $%{y:,.0f}<extra></extra>",
)
st.plotly_chart(fig_region_bar, use_container_width=True)

# ─────────────────────────────────────────────
# 4. Category Revenue Over Time (stacked area)
# ─────────────────────────────────────────────
st.markdown('<div class="premium-divider"></div>', unsafe_allow_html=True)
st.markdown('<div class="section-header">📊 Category Revenue Over Time</div>', unsafe_allow_html=True)

cat_monthly = (
    filtered.groupby(["Month", "Category"])["Revenue"]
    .sum()
    .reset_index()
    .sort_values("Month")
)

fig_area = px.area(
    cat_monthly,
    x="Month",
    y="Revenue",
    color="Category",
    color_discrete_sequence=PLOTLY_COLORS,
    hover_data={"Revenue": ":$,.0f"},
)
fig_area.update_layout(
    **CHART_LAYOUT,
    height=400,
    xaxis_title="Month",
    yaxis_title="Revenue ($)",
    legend_title_text="Category",
)
st.plotly_chart(fig_area, use_container_width=True)

# ─────────────────────────────────────────────
# Footer
# ─────────────────────────────────────────────
st.markdown('<div class="premium-divider"></div>', unsafe_allow_html=True)
st.markdown(
    "<p style='text-align:center; color:#5a5a7a; font-size:0.78rem; padding: 8px 0;'>"
    "🏆 Sales Analytics Dashboard &nbsp;•&nbsp; Powered by Streamlit & Plotly &nbsp;•&nbsp; "
    f"Data covers {df['Date'].min().strftime('%b %Y')} – {df['Date'].max().strftime('%b %Y')}</p>",
    unsafe_allow_html=True,
)

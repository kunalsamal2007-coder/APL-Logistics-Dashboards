import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go

st.set_page_config(page_title="APL Logistics | Executive Intelligence", layout="wide")

st.markdown("""
    <style>
    /* Main Background & Fonts */
    .stApp {
        background-color: #0d1117;
        color: #f0f6fc;
        font-family: 'Inter', sans-serif;
    }
    
    /* Elegant Sidebar Customization */
    [data-testid="stSidebar"] {
        background-color: #161b22 !important;
        border-right: 1px solid #30363d;
    }
    
    /* Luxurious KPI Card Styles */
    .kpi-container {
        background: linear-gradient(145deg, #1f242c, #161b22);
        border: 1px solid #30363d;
        border-top: 3px solid #d4af37; /* Champagne Gold Accent Line */
        border-radius: 12px;
        padding: 25px;
        text-align: center;
        box-shadow: 0 4px 20px rgba(0,0,0,0.4);
        margin-bottom: 15px;
    }
    .kpi-title {
        font-size: 14px;
        text-transform: uppercase;
        letter-spacing: 1.5px;
        color: #8b949e;
        margin-bottom: 8px;
    }
    .kpi-value {
        font-size: 28px;
        font-weight: 700;
        color: #ffffff;
    }
    .kpi-sim-value {
        font-size: 28px;
        font-weight: 700;
        color: #d4af37; /* Gold highlight for simulated numbers */
    }
    
    /* Tab Styling Overrides */
    .stTabs [data-baseweb="tab-list"] {
        gap: 10px;
    }
    .stTabs [data-baseweb="tab"] {
        background-color: #161b22;
        border: 1px solid #30363d;
        border-radius: 6px 6px 0px 0px;
        padding: 10px 20px;
        color: #8b949e;
    }
    .stTabs [aria-selected="true"] {
        background-color: #1f242c !important;
        color: #d4af37 !important;
        border-bottom: 2px solid #d4af37 !important;
    }
    </style>
""", unsafe_allow_html=True)

@st.cache_data
def load_real_data():
    try:
        df = pd.read_csv("DataCoSupplyChainDataset.csv", encoding="latin1")
        
        df = df[df['Sales'] > 0]
        df = df.dropna(subset=['Customer Id', 'Product Name', 'Market', 'Order Region'])
        
        if 'Customer Fname' in df.columns and 'Customer Lname' in df.columns:
            df['Customer Name'] = df['Customer Fname'].astype(str) + " " + df['Customer Lname'].astype(str)
        else:
            df['Customer Name'] = df['Customer Id'].astype(str)
            
        return df
    except Exception as e:
        st.error(f"Error loading your dataset file: {e}")
        return pd.DataFrame()

df = load_real_data()

if df.empty:
    st.warning("⚠️ Please ensure 'DataCoSupplyChainDataset.csv' is in the exact same directory folder as your pg.py script.")
else:
    st.sidebar.markdown("<h2 style='color:#d4af37; font-size:22px;'>👑 APEX CONTROLS</h2>", unsafe_allow_html=True)
    st.sidebar.markdown("---")

    markets = ["All Markets"] + list(df['Market'].unique())
    selected_market = st.sidebar.selectbox("Select Market", markets)

    segments = ["All Customer Segments"] + list(df['Customer Segment'].unique())
    selected_segment = st.sidebar.selectbox("Select Customer Segment", segments)

    st.sidebar.markdown("---")
    st.sidebar.markdown("<p style='color:#8b949e; font-size:13px; letter-spacing:1px;'>WHAT-IF DISCOUNT SIMULATION</p>", unsafe_allow_html=True)
    discount_adjustment = st.sidebar.slider(
        "Simulate changing all current discount rates by:", 
        min_value=-50, max_value=50, value=0, step=5, format="%d%%"
    )

    filtered_df = df.copy()
    if selected_market != "All Markets":
        filtered_df = filtered_df[filtered_df['Market'] == selected_market]
    if selected_segment != "All Customer Segments":
        filtered_df = filtered_df[filtered_df['Customer Segment'] == selected_segment]

    filtered_df['Simulated Profit'] = filtered_df['Order Profit Per Order'] - (filtered_df['Order Item Discount'] * (discount_adjustment / 100))

    st.markdown("<h1 style='text-align: center; color: #ffffff; font-weight: 800; font-size: 34px; letter-spacing: 1px;'>COMMERCIAL INTELLIGENCE SUITE</h1>", unsafe_allow_html=True)
    st.markdown("<p style='text-align: center; color: #d4af37; text-transform: uppercase; letter-spacing: 3px; font-size: 13px; margin-bottom: 40px;'>APL Logistics Executive Operations Control</p>", unsafe_allow_html=True)

    total_revenue = filtered_df['Sales'].sum()
    total_profit = filtered_df['Order Profit Per Order'].sum()
    simulated_total_profit = filtered_df['Simulated Profit'].sum()
    overall_margin = (total_profit / total_revenue) * 100 if total_revenue > 0 else 0

    card1, card2, card3, card4 = st.columns(4)
    with card1:
        st.markdown(f"<div class='kpi-container'><div class='kpi-title'>Total Revenue</div><div class='kpi-value'>${total_revenue:,.2f}</div></div>", unsafe_allow_html=True)
    with card2:
        st.markdown(f"<div class='kpi-container'><div class='kpi-title'>Total Profit</div><div class='kpi-value'>${total_profit:,.2f}</div></div>", unsafe_allow_html=True)
    with card3:
        st.markdown(f"<div class='kpi-container'><div class='kpi-title'>Profit Margin (%)</div><div class='kpi-value'>{overall_margin:.2f}%</div></div>", unsafe_allow_html=True)
    with card4:
        st.markdown(f"<div class='kpi-container'><div class='kpi-title'>Simulated Profit</div><div class='kpi-sim-value'>${simulated_total_profit:,.2f}</div></div>", unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    tab1, tab2, tab3 = st.tabs(["📊 Customer Value Analysis", "📦 Product & Category Performance", "📉 Discount Impact Diagnostics"])

    plotly_layout_dark = dict(
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        font=dict(color='#8b949e', family='Inter'),
        xaxis=dict(gridcolor='#21262d', zerolinecolor='#21262d'),
        yaxis=dict(gridcolor='#21262d', zerolinecolor='#21262d')
    )

    with tab1:
        st.markdown("<h3 style='color:#ffffff; font-size:18px; margin-bottom:20px;'>Customer Profit Contribution</h3>", unsafe_allow_html=True)
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("<p style='color:#d4af37; font-weight:600;'>Top 10 Most Profitable Customers</p>", unsafe_allow_html=True)
            top_cust = filtered_df.groupby('Customer Name')['Order Profit Per Order'].sum().nlargest(10).reset_index()
            fig1 = px.bar(top_cust, x='Order Profit Per Order', y='Customer Name', orientation='h', color_discrete_sequence=['#d4af37'])
            fig1.update_layout(plotly_layout_dark, yaxis={'categoryorder':'total ascending'})
            st.plotly_chart(fig1, use_container_width=True)
            
        with col2:
            st.markdown("<p style='color:#f85149; font-weight:600;'>Top 10 Most Loss-Making Customers</p>", unsafe_allow_html=True)
            bottom_cust = filtered_df.groupby('Customer Name')['Order Profit Per Order'].sum().nsmallest(10).reset_index()
            fig2 = px.bar(bottom_cust, x='Order Profit Per Order', y='Customer Name', orientation='h', color_discrete_sequence=['#f85149'])
            fig2.update_layout(plotly_layout_dark, yaxis={'categoryorder':'total descending'})
            st.plotly_chart(fig2, use_container_width=True)

    with tab2:
        st.markdown("<h3 style='color:#ffffff; font-size:18px; margin-bottom:20px;'>Profitability by Market and Product Category</h3>", unsafe_allow_html=True)
        heatmap_data = filtered_df.groupby(['Market', 'Category Name'])['Order Profit Per Order'].sum().unstack(fill_value=0)
        
        fig_heat = px.imshow(
            heatmap_data, 
            labels=dict(x="Category Name", y="Market", color="Profit ($)"),
            color_continuous_scale=['#161b22', '#1f242c', '#d4af37']
        )
        fig_heat.update_layout(plotly_layout_dark)
        st.plotly_chart(fig_heat, use_container_width=True)

    with tab3:
        st.markdown("<h3 style='color:#ffffff; font-size:18px; margin-bottom:20px;'>Discount Rate vs Profit Ratio</h3>", unsafe_allow_html=True)
        fig_scatter = px.scatter(
            filtered_df, x='Order Item Discount Rate', y='Order Item Profit Ratio', 
            color='Order Region', 
            color_discrete_sequence=['#38bdf8', '#a855f7', '#f43f5e', '#10b981', '#fbbf24'],
            hover_name='Product Name'
        )
        fig_scatter.update_layout(plotly_layout_dark)
        st.plotly_chart(fig_scatter, use_container_width=True)
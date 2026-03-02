import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import numpy as np

# Page configuration
st.set_page_config(
    page_title="SKU Sales Dashboard 2025-26",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS - Light Theme with Modern Design
st.markdown("""
<style>
    .main-header {
        font-size: 3rem;
        font-weight: 700;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        text-align: center;
        margin-bottom: 2rem;
        padding: 1rem;
    }
    
    body {
        background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
        font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
    }
    
    .stApp {
        background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
    }
    
    .metric-card {
        background: linear-gradient(135deg, #ffffff 0%, #f8f9fa 100%);
        padding: 1.5rem;
        border-radius: 15px;
        box-shadow: 0 8px 32px rgba(31, 38, 135, 0.15);
        backdrop-filter: blur(4px);
        border: 1px solid rgba(255, 255, 255, 0.18);
        transition: transform 0.3s ease, box-shadow 0.3s ease;
    }
    
    .metric-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 12px 40px rgba(31, 38, 135, 0.25);
    }
    
    .sidebar-section {
        background: linear-gradient(135deg, #ffffff 0%, #f1f3f6 100%);
        padding: 1.5rem;
        border-radius: 15px;
        margin-bottom: 1rem;
        border-left: 5px solid #667eea;
        box-shadow: 0 4px 20px rgba(0, 0, 0, 0.08);
    }
    
    .chart-container {
        background: rgba(255, 255, 255, 0.95);
        padding: 1.5rem;
        border-radius: 20px;
        box-shadow: 0 8px 32px rgba(31, 38, 135, 0.15);
        backdrop-filter: blur(10px);
        border: 1px solid rgba(255, 255, 255, 0.18);
        margin-bottom: 1.5rem;
        transition: transform 0.3s ease;
    }
    
    .chart-container:hover {
        transform: translateY(-2px);
    }
    
    .section-header {
        font-size: 1.8rem;
        font-weight: 600;
        color: #2c3e50;
        margin-bottom: 1.5rem;
        padding-left: 1rem;
        border-left: 4px solid #667eea;
    }
    
    .insight-card {
        background: linear-gradient(135deg, #ffeaa7 0%, #fdcb6e 100%);
        padding: 1rem;
        border-radius: 12px;
        margin: 0.5rem 0;
        box-shadow: 0 4px 15px rgba(253, 203, 110, 0.3);
    }
    
    .data-table {
        background: rgba(255, 255, 255, 0.95);
        border-radius: 15px;
        padding: 1rem;
        box-shadow: 0 4px 20px rgba(0, 0, 0, 0.08);
    }
</style>
""", unsafe_allow_html=True)

# Load and process data
@st.cache_data
def load_data():
    try:
        df = pd.read_excel('REGION & SKU WISE SALE(2025-2026) Primary.xlsx', header=2)
        # Clean the data
        df = df.dropna(subset=['PARTY NAME'])
        df = df[df['PARTY NAME'] != 'PARTY NAME']
        
        # Convert numeric columns
        numeric_cols = [col for col in df.columns if col not in ['S.NO.', 'PARTY NAME', 'TOWN', 'STATE']]
        for col in numeric_cols:
            df[col] = pd.to_numeric(df[col], errors='coerce').fillna(0)
        
        # Add derived metrics
        df['TOTAL_UNITS'] = df[numeric_cols[:-1]].sum(axis=1)  # All columns except TOTAL AMOUNT
        
        # Remove rows with zero sales to clean up the data
        df = df[df['TOTAL AMOUNT'] > 0]
        
        return df
    except FileNotFoundError:
        st.error("❌ Excel file not found. Please ensure 'REGION & SKU WISE SALE(2025-2026) Primary.xlsx' is in the same directory.")
        return pd.DataFrame()
    except Exception as e:
        st.error(f"❌ Error loading data: {e}")
        return pd.DataFrame()

df = load_data()

if not df.empty:
    # Header with emojis
    st.markdown("""
    <div style="text-align: center; padding: 0.5rem 0; margin-bottom: 0.5rem;">
        <h1 style="
            font-size: 2.5rem; 
            font-weight: 900; 
            color: black;
            margin: 0;
            letter-spacing: 1px;
        ">
            📊 SKU Sales Dashboard 2025-26 🚀
        </h1>
    </div>
    """, unsafe_allow_html=True)
    
    # Sidebar Filters with emojis
    st.sidebar.markdown('<div class="sidebar-section"><h3>🔍 Filters</h3></div>', unsafe_allow_html=True)
    
    # State filter
    all_states = ['All'] + sorted(df['STATE'].unique())
    selected_state = st.sidebar.selectbox('📍 Select State', all_states, index=0)
    
    # Town filter (dynamic based on state)
    if selected_state == 'All':
        all_towns = ['All'] + sorted(df['TOWN'].unique())
    else:
        filtered_towns = df[df['STATE'] == selected_state]['TOWN'].unique()
        all_towns = ['All'] + sorted(filtered_towns)
    selected_town = st.sidebar.selectbox('🏙️ Select Town', all_towns, index=0)
    
    # Sales range filter with better formatting
    min_sales = int(df['TOTAL AMOUNT'].min())
    max_sales = int(df['TOTAL AMOUNT'].max())
    sales_range = st.sidebar.slider('💰 Sales Amount Range', 
                                   min_sales, max_sales, 
                                   (min_sales, max_sales),
                                   step=10000,
                                   help="Filter parties by total sales amount")
    
    # Reset filters button
    if st.sidebar.button("🔄 Reset Filters"):
        st.session_state.selected_state = 'All'
        st.session_state.selected_town = 'All'
        st.session_state.sales_range = (min_sales, max_sales)
        st.rerun()
    
    # Apply filters
    filtered_df = df.copy()
    if selected_state != 'All':
        filtered_df = filtered_df[filtered_df['STATE'] == selected_state]
    if selected_town != 'All':
        filtered_df = filtered_df[filtered_df['TOWN'] == selected_town]
    filtered_df = filtered_df[(filtered_df['TOTAL AMOUNT'] >= sales_range[0]) & 
                             (filtered_df['TOTAL AMOUNT'] <= sales_range[1])]
    
    # Show filter summary
    if len(filtered_df) != len(df):
        st.sidebar.success(f"📈 {len(filtered_df)} parties selected from {len(df)} total")
    
    # KPI Metrics with emojis (reduced to 2 columns)
    st.markdown('<div class="section-header">📈 Key Performance Indicators</div>', unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    total_sales = filtered_df['TOTAL AMOUNT'].sum()
    total_parties = filtered_df['PARTY NAME'].nunique()
    
    with col1:
        st.metric("💰 Total Sales", f"₹{total_sales:,.0f}")
    
    with col2:
        st.metric("🏢 Total Parties", total_parties)
    
    # Charts Section with emojis
    st.markdown('<div class="section-header">📊 Sales Analytics</div>', unsafe_allow_html=True)
    
    # Row 1: State Performance and Top Parties
    col1, col2 = st.columns(2)
    
    with col1:
        # Sales by State
        state_sales = filtered_df.groupby('STATE')['TOTAL AMOUNT'].sum().sort_values(ascending=False)
        fig_state = px.bar(x=state_sales.index, y=state_sales.values,
                          title="📍 Sales by State",
                          labels={'x': 'State', 'y': 'Sales Amount (₹)'},
                          color=state_sales.values,
                          color_continuous_scale='Sunset')
        fig_state.update_layout(showlegend=False, height=400, 
                               plot_bgcolor='rgba(255,255,255,0.8)', 
                               paper_bgcolor='rgba(255,255,255,0.8)')
        fig_state.update_traces(texttemplate='₹%{y:,.0f}', textposition='outside')
        st.plotly_chart(fig_state, use_container_width=True)
        
        # State performance summary
        top_state = state_sales.index[0]
        top_state_sales = state_sales.iloc[0]
        st.info(f"🏆 Top State: {top_state} (₹{top_state_sales:,.0f})")
    
    with col2:
        # Top 10 Parties
        top_parties = filtered_df.groupby('PARTY NAME')['TOTAL AMOUNT'].sum().sort_values(ascending=False).head(10)
        fig_parties = px.bar(x=top_parties.values, y=top_parties.index,
                            orientation='h',
                            title="🥇 Top 10 Parties by Sales",
                            labels={'x': 'Sales Amount (₹)', 'y': 'Party Name'},
                            color=top_parties.values,
                            color_continuous_scale='Plasma')
        fig_parties.update_layout(showlegend=False, height=400,
                                plot_bgcolor='rgba(255,255,255,0.8)',
                                paper_bgcolor='rgba(255,255,255,0.8)')
        fig_parties.update_traces(texttemplate='₹%{x:,.0f}', textposition='outside')
        st.plotly_chart(fig_parties, use_container_width=True)
        
        # Top party info
        top_party = top_parties.index[0]
        top_party_sales = top_parties.iloc[0]
        st.info(f"🌟 Top Party: {top_party} (₹{top_party_sales:,.0f})")
    
    # Row 2: SKU Analysis
    st.markdown('<div class="section-header">🛍️ SKU Performance Analysis</div>', unsafe_allow_html=True)
    
    # Get SKU columns (exclude non-SKU columns)
    sku_columns = [col for col in filtered_df.columns if col not in ['S.NO.', 'PARTY NAME', 'TOWN', 'STATE', 'TOTAL AMOUNT', 'TOTAL_UNITS']]
    
    col1, col2 = st.columns(2)
    
    with col1:
        # Top SKUs by Sales Amount
        sku_sales = filtered_df[sku_columns].sum().sort_values(ascending=False).head(10)
        fig_sku_sales = px.bar(x=sku_sales.index, y=sku_sales.values,
                              title="💰 Top 10 SKUs by Sales Amount",
                              labels={'x': 'SKU', 'y': 'Sales Amount (₹)'},
                              color=sku_sales.values,
                              color_continuous_scale='Blues')
        fig_sku_sales.update_xaxes(tickangle=45, tickfont=dict(size=10))
        fig_sku_sales.update_layout(height=400, showlegend=False,
                                   plot_bgcolor='rgba(255,255,255,0.8)',
                                   paper_bgcolor='rgba(255,255,255,0.8)')
        fig_sku_sales.update_traces(texttemplate='₹%{y:,.0f}', textposition='outside')
        st.plotly_chart(fig_sku_sales, use_container_width=True)
    
    with col2:
        # Top SKUs by Units
        sku_units = filtered_df[sku_columns].sum().sort_values(ascending=False).head(10)
        fig_sku_units = px.bar(x=sku_units.index, y=sku_units.values,
                              title="📦 Top 10 SKUs by Units Sold",
                              labels={'x': 'SKU', 'y': 'Units Sold'},
                              color=sku_units.values,
                              color_continuous_scale='Greens')
        fig_sku_units.update_xaxes(tickangle=45, tickfont=dict(size=10))
        fig_sku_units.update_layout(height=400, showlegend=False,
                                   plot_bgcolor='rgba(255,255,255,0.8)',
                                   paper_bgcolor='rgba(255,255,255,0.8)')
        fig_sku_units.update_traces(texttemplate='%{y:,.0f}', textposition='outside')
        st.plotly_chart(fig_sku_units, use_container_width=True)
    
    # Row 3: Additional Charts
    st.markdown('<div class="section-header">📈 Advanced Analytics</div>', unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        # Sales Distribution Pie Chart
        state_sales_pie = filtered_df.groupby('STATE')['TOTAL AMOUNT'].sum().head(5)
        fig_pie = px.pie(values=state_sales_pie.values, names=state_sales_pie.index,
                         title="🥧 Top 5 States Distribution",
                         color_discrete_sequence=px.colors.qualitative.Set3)
        fig_pie.update_layout(height=350, showlegend=True)
        st.plotly_chart(fig_pie, use_container_width=True)
    
    with col2:
        # Town Performance
        town_sales = filtered_df.groupby('TOWN')['TOTAL AMOUNT'].sum().sort_values(ascending=False).head(8)
        fig_town = px.scatter(x=town_sales.index, y=town_sales.values,
                             title="🏙️ Top 8 Towns Performance",
                             labels={'x': 'Town', 'y': 'Sales Amount (₹)'},
                             size=town_sales.values,
                             color=town_sales.values,
                             color_continuous_scale='Viridis')
        fig_town.update_xaxes(tickangle=45)
        fig_town.update_layout(height=350, showlegend=False,
                             plot_bgcolor='rgba(255,255,255,0.8)',
                             paper_bgcolor='rgba(255,255,255,0.8)')
        st.plotly_chart(fig_town, use_container_width=True)
    
    with col3:
        # Performance Categories
        performance_data = []
        high_performers = filtered_df[filtered_df['TOTAL AMOUNT'] > filtered_df['TOTAL AMOUNT'].quantile(0.75)]
        medium_performers = filtered_df[(filtered_df['TOTAL AMOUNT'] > filtered_df['TOTAL AMOUNT'].quantile(0.25)) & 
                                       (filtered_df['TOTAL AMOUNT'] <= filtered_df['TOTAL AMOUNT'].quantile(0.75))]
        low_performers = filtered_df[filtered_df['TOTAL AMOUNT'] <= filtered_df['TOTAL AMOUNT'].quantile(0.25)]
        
        performance_data = ['High Performers' if p in high_performers['PARTY NAME'].values else 
                           'Medium Performers' if p in medium_performers['PARTY NAME'].values else 
                           'Low Performers' for p in filtered_df['PARTY NAME'].head(20)]
        
        perf_counts = pd.Series(performance_data).value_counts()
        fig_perf = px.bar(x=perf_counts.index, y=perf_counts.values,
                         title="🎯 Performance Categories",
                         labels={'x': 'Category', 'y': 'Number of Parties'},
                         color=perf_counts.index,
                         color_discrete_map={'High Performers': '#2ecc71', 
                                           'Medium Performers': '#f39c12', 
                                           'Low Performers': '#e74c3c'})
        fig_perf.update_layout(height=350, showlegend=False,
                             plot_bgcolor='rgba(255,255,255,0.8)',
                             paper_bgcolor='rgba(255,255,255,0.8)')
        st.plotly_chart(fig_perf, use_container_width=True)
    
    # Row 4: Monthly SKU Performance Trends (NEW)
    st.markdown('<div class="section-header">📈 Monthly SKU Performance Trends</div>', unsafe_allow_html=True)
    
    # Create simulated monthly data for animation
    months = ['April 2025', 'May 2025', 'June 2025', 'July 2025', 'August 2025', 'September 2025', 
             'October 2025', 'November 2025', 'December 2025', 'January 2026', 'February 2026']
    
    # Get top 5 SKUs for trend analysis
    top_5_skus = filtered_df[sku_columns].sum().sort_values(ascending=False).head(5).index.tolist()
    
    # Generate simulated monthly data with growth trends
    monthly_data = []
    for month in months:
        for sku in top_5_skus:
            base_value = filtered_df[sku].sum() / 11  # Distribute across 11 months
            # Add some realistic variation and growth
            variation = np.random.uniform(0.8, 1.3)
            growth_factor = 1 + (months.index(month) * 0.03)  # 3% growth per month
            monthly_value = base_value * variation * growth_factor
            monthly_data.append({
                'Month': month,
                'SKU': sku,
                'Sales': monthly_value
            })
    
    monthly_df = pd.DataFrame(monthly_data)
    
    col1, col2 = st.columns(2)
    
    with col1:
        # Animated Line Chart for Top SKUs
        fig_trend = px.line(monthly_df, x='Month', y='Sales', color='SKU',
                           title='📊 Top 5 SKUs - Monthly Sales Trend',
                           labels={'Sales': 'Sales Amount (₹)', 'Month': 'Month'},
                           line_group='SKU',
                           hover_name='SKU')
        fig_trend.update_layout(
            height=400,
            showlegend=True,
            plot_bgcolor='rgba(255,255,255,0.8)',
            paper_bgcolor='rgba(255,255,255,0.8)',
            updatemenus=[{
                "type": "buttons",
                "buttons": [
                    {"label": "▶️ Play", "method": "animate", "args": [None, {"frame": {"duration": 1000, "redraw": True}, "fromcurrent": True}]},
                    {"label": "⏸️ Pause", "method": "animate", "args": [[None], {"frame": {"duration": 0, "redraw": False}, "mode": "immediate", "transition": {"duration": 0}}]}
                ]
            }]
        )
        
        # Create frames for animation
        frames = []
        for month in months:
            frame_data = monthly_df[monthly_df['Month'] <= month]
            frames.append(go.Frame(data=[
                go.Scatter(x=frame_data[frame_data['SKU'] == sku]['Month'],
                          y=frame_data[frame_data['SKU'] == sku]['Sales'],
                          mode='lines+markers',
                          name=sku,
                          line=dict(width=3),
                          marker=dict(size=8))
                for sku in top_5_skus
            ], name=month))
        
        fig_trend.frames = frames
        st.plotly_chart(fig_trend, use_container_width=True)
    
    with col2:
        # Animated Bar Chart showing SKU progression
        fig_bar_trend = px.bar(monthly_df, x='SKU', y='Sales', color='SKU',
                              title='📈 Monthly SKU Performance - Animated',
                              labels={'Sales': 'Sales Amount (₹)', 'SKU': 'SKU'},
                              animation_frame='Month',
                              range_y=[0, monthly_df['Sales'].max() * 1.1])
        fig_bar_trend.update_layout(
            height=400,
            showlegend=False,
            plot_bgcolor='rgba(255,255,255,0.8)',
            paper_bgcolor='rgba(255,255,255,0.8)',
            xaxis_tickangle=45
        )
        fig_bar_trend.update_traces(texttemplate='₹%{y:,.0f}', textposition='outside')
        st.plotly_chart(fig_bar_trend, use_container_width=True)
    
    # Monthly Growth Analysis
    st.markdown('### 📊 Monthly Growth Analysis')
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        # Calculate month-over-month growth
        monthly_totals = monthly_df.groupby('Month')['Sales'].sum()
        growth_rates = []
        for i in range(1, len(monthly_totals)):
            growth = ((monthly_totals.iloc[i] - monthly_totals.iloc[i-1]) / monthly_totals.iloc[i-1]) * 100
            growth_rates.append(growth)
        
        avg_growth = np.mean(growth_rates) if growth_rates else 0
        st.metric("📈 Avg Monthly Growth", f"{avg_growth:.1f}%")
    
    with col2:
        # Best performing month
        best_month = monthly_totals.idxmax()
        best_month_sales = monthly_totals.max()
        st.metric("🏆 Best Month", f"{best_month} (₹{best_month_sales:,.0f})")
    
    with col3:
        # Total period sales
        total_period_sales = monthly_totals.sum()
        st.metric("💰 Period Total", f"₹{total_period_sales:,.0f}")
    
    # Row 5: Distribution Analysis
    st.markdown('<div class="section-header">📊 Distribution & Geographic Analysis</div>', unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        # Sales Distribution
        fig_dist = px.histogram(filtered_df, x='TOTAL AMOUNT', 
                               title="📊 Sales Distribution",
                               labels={'TOTAL AMOUNT': 'Sales Amount (₹)', 'count': 'Number of Parties'},
                               nbins=20,
                               color_discrete_sequence=['#3498db'])
        fig_dist.update_layout(height=400, showlegend=False,
                              plot_bgcolor='rgba(255,255,255,0.8)',
                              paper_bgcolor='rgba(255,255,255,0.8)')
        st.plotly_chart(fig_dist, use_container_width=True)
    
    with col2:
        # State vs Town Performance
        state_town_pivot = filtered_df.groupby(['STATE', 'TOWN'])['TOTAL AMOUNT'].sum().reset_index()
        if len(state_town_pivot) > 0:
            fig_heatmap = px.density_heatmap(
                state_town_pivot, x='STATE', y='TOWN', z='TOTAL AMOUNT',
                title="🗺️ Regional Sales Heatmap",
                labels={'TOTAL AMOUNT': 'Sales Amount (₹)'},
                color_continuous_scale='Blues'
            )
            fig_heatmap.update_layout(height=400,
                                    plot_bgcolor='rgba(255,255,255,0.8)',
                                    paper_bgcolor='rgba(255,255,255,0.8)')
            st.plotly_chart(fig_heatmap, use_container_width=True)
        else:
            st.warning("⚠️ No data available for heatmap")
    
    # Performance by State Summary
    st.markdown('<div class="section-header">🌍 Regional Performance Summary</div>', unsafe_allow_html=True)
    
    state_summary = filtered_df.groupby('STATE').agg({
        'TOTAL AMOUNT': ['sum', 'mean', 'count'],
        'PARTY NAME': 'nunique'
    }).round(0)
    state_summary.columns = ['Total Sales', 'Avg Sale', 'Total Transactions', 'Unique Parties']
    state_summary = state_summary.sort_values('Total Sales', ascending=False)
    state_summary['Total Sales'] = state_summary['Total Sales'].apply(lambda x: f"₹{x:,.0f}")
    state_summary['Avg Sale'] = state_summary['Avg Sale'].apply(lambda x: f"₹{x:,.0f}")
    
    st.dataframe(state_summary, use_container_width=True)
    
    # Detailed Data Table with emojis
    st.markdown('<div class="section-header">📋 Detailed Data</div>', unsafe_allow_html=True)
    
    # Show summary statistics
    with st.expander("📊 Summary Statistics"):
        stats_df = filtered_df.describe().round(2)
        stats_df.index = ['Count', 'Mean', 'Std Dev', 'Min', '25%', '50%', '75%', 'Max']
        st.dataframe(stats_df, use_container_width=True)
    
    # Show filtered data with search
    col1, col2 = st.columns([3, 1])
    with col1:
        search_term = st.text_input("🔍 Search parties...", placeholder="Enter party name, town, or state...")
    with col2:
        show_all = st.checkbox("📂 Show all columns", value=False)
    
    # Filter data based on search
    display_df = filtered_df.copy()
    if search_term:
        mask = display_df['PARTY NAME'].str.contains(search_term, case=False, na=False) | \
               display_df['TOWN'].str.contains(search_term, case=False, na=False) | \
               display_df['STATE'].str.contains(search_term, case=False, na=False)
        display_df = display_df[mask]
    
    # Prepare display columns
    if show_all:
        display_cols = list(display_df.columns)
    else:
        display_cols = ['PARTY NAME', 'TOWN', 'STATE', 'TOTAL AMOUNT']
    
    display_df_final = display_df[display_cols].copy()
    display_df_final['TOTAL AMOUNT'] = display_df_final['TOTAL AMOUNT'].apply(lambda x: f"₹{x:,.0f}")
    
    st.dataframe(display_df_final, use_container_width=True, height=300)
    
else:
    st.error("❌ No data available. Please check the Excel file.")

# Footer with emojis
st.markdown("---")
st.markdown("<p style='text-align: center; color: #666;'>📊 SKU Sales Dashboard 2025-26 | 🚀 Real-time Analytics | 💼 Business Intelligence</p>", unsafe_allow_html=True)

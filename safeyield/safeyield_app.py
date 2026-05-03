import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
from datetime import datetime, timedelta
import numpy as np

# Page config
st.set_page_config(
    page_title="SafeYield - DeFi Risk Intelligence",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
    <style>
    .main-header {
        font-size: 3rem;
        font-weight: bold;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 0.5rem;
    }
    .tagline {
        font-size: 1.2rem;
        color: #666;
        text-align: center;
        margin-bottom: 2rem;
    }
    .metric-card {
        background-color: #f0f2f6;
        padding: 1.5rem;
        border-radius: 10px;
        border-left: 5px solid #1f77b4;
    }
    .risk-high {
        color: #d62728;
        font-weight: bold;
    }
    .risk-medium {
        color: #ff7f0e;
        font-weight: bold;
    }
    .risk-low {
        color: #2ca02c;
        font-weight: bold;
    }
    .protocol-card {
        border: 2px solid #e0e0e0;
        border-radius: 10px;
        padding: 1rem;
        margin: 0.5rem 0;
        background-color: white;
    }
    </style>
""", unsafe_allow_html=True)

# Sample data generation functions
@st.cache_data
def generate_protocol_data():
    """Generate sample protocol data with risk scores"""
    protocols = {
        'Aave': {
            'risk_score': 8.5,
            'apy': 4.2,
            'tvl': 5200000000,
            'audit_score': 9.0,
            'tvl_stability': 8.5,
            'protocol_age': 48,
            'team_transparency': 9.0,
            'insurance': 7.0,
            'exploit_history': 9.0,
            'admin_key_safety': 8.0,
            'category': 'Lending',
            'chain': 'Ethereum',
            'audited_by': 'OpenZeppelin, Trail of Bits, Consensys',
            'last_audit': '2024-01-15'
        },
        'Compound': {
            'risk_score': 8.2,
            'apy': 3.8,
            'tvl': 3100000000,
            'audit_score': 8.5,
            'tvl_stability': 8.0,
            'protocol_age': 60,
            'team_transparency': 9.0,
            'insurance': 6.5,
            'exploit_history': 8.5,
            'admin_key_safety': 8.0,
            'category': 'Lending',
            'chain': 'Ethereum',
            'audited_by': 'OpenZeppelin, Trail of Bits',
            'last_audit': '2023-11-20'
        },
        'Curve Finance': {
            'risk_score': 7.8,
            'apy': 5.1,
            'tvl': 4800000000,
            'audit_score': 8.0,
            'tvl_stability': 7.5,
            'protocol_age': 52,
            'team_transparency': 7.5,
            'insurance': 7.5,
            'exploit_history': 7.0,
            'admin_key_safety': 7.5,
            'category': 'DEX',
            'chain': 'Ethereum',
            'audited_by': 'Trail of Bits, MixBytes',
            'last_audit': '2024-02-10'
        },
        'Uniswap V3': {
            'risk_score': 7.5,
            'apy': 6.2,
            'tvl': 3500000000,
            'audit_score': 8.5,
            'tvl_stability': 7.0,
            'protocol_age': 36,
            'team_transparency': 8.5,
            'insurance': 6.0,
            'exploit_history': 8.0,
            'admin_key_safety': 9.0,
            'category': 'DEX',
            'chain': 'Ethereum',
            'audited_by': 'ABDK, Trail of Bits',
            'last_audit': '2023-09-15'
        },
        'MakerDAO': {
            'risk_score': 8.0,
            'apy': 3.5,
            'tvl': 5800000000,
            'audit_score': 8.5,
            'tvl_stability': 8.0,
            'protocol_age': 72,
            'team_transparency': 8.5,
            'insurance': 7.0,
            'exploit_history': 8.5,
            'admin_key_safety': 8.0,
            'category': 'Lending',
            'chain': 'Ethereum',
            'audited_by': 'Trail of Bits, Runtime Verification',
            'last_audit': '2024-03-01'
        },
        'Yearn Finance': {
            'risk_score': 6.8,
            'apy': 7.5,
            'tvl': 420000000,
            'audit_score': 7.0,
            'tvl_stability': 6.5,
            'protocol_age': 44,
            'team_transparency': 7.0,
            'insurance': 6.0,
            'exploit_history': 6.5,
            'admin_key_safety': 7.0,
            'category': 'Yield Aggregator',
            'chain': 'Ethereum',
            'audited_by': 'MixBytes, PeckShield',
            'last_audit': '2023-12-05'
        },
        'Convex Finance': {
            'risk_score': 6.5,
            'apy': 8.2,
            'tvl': 2200000000,
            'audit_score': 6.5,
            'tvl_stability': 6.0,
            'protocol_age': 30,
            'team_transparency': 6.5,
            'insurance': 5.5,
            'exploit_history': 7.0,
            'admin_key_safety': 6.5,
            'category': 'Yield Aggregator',
            'chain': 'Ethereum',
            'audited_by': 'MixBytes',
            'last_audit': '2023-08-20'
        },
        'Balancer': {
            'risk_score': 7.2,
            'apy': 5.8,
            'tvl': 1100000000,
            'audit_score': 7.5,
            'tvl_stability': 6.8,
            'protocol_age': 42,
            'team_transparency': 7.5,
            'insurance': 6.5,
            'exploit_history': 6.5,
            'admin_key_safety': 7.5,
            'category': 'DEX',
            'chain': 'Ethereum',
            'audited_by': 'Trail of Bits, OpenZeppelin',
            'last_audit': '2023-10-12'
        },
        'Lido Finance': {
            'risk_score': 7.0,
            'apy': 4.5,
            'tvl': 9500000000,
            'audit_score': 7.5,
            'tvl_stability': 7.5,
            'protocol_age': 38,
            'team_transparency': 7.0,
            'insurance': 6.5,
            'exploit_history': 7.5,
            'admin_key_safety': 6.5,
            'category': 'Staking',
            'chain': 'Ethereum',
            'audited_by': 'Sigma Prime, MixBytes',
            'last_audit': '2024-01-08'
        },
        'Rocket Pool': {
            'risk_score': 7.3,
            'apy': 4.3,
            'tvl': 1800000000,
            'audit_score': 7.8,
            'tvl_stability': 7.0,
            'protocol_age': 28,
            'team_transparency': 7.5,
            'insurance': 6.0,
            'exploit_history': 8.0,
            'admin_key_safety': 7.0,
            'category': 'Staking',
            'chain': 'Ethereum',
            'audited_by': 'Sigma Prime, Consensys',
            'last_audit': '2023-11-25'
        }
    }
    return protocols

@st.cache_data
def generate_historical_data(protocol_name, months=6):
    """Generate historical risk and APY data"""
    dates = pd.date_range(end=datetime.now(), periods=months*30, freq='D')
    
    # Base values from protocol data
    protocols = generate_protocol_data()
    base_risk = protocols[protocol_name]['risk_score']
    base_apy = protocols[protocol_name]['apy']
    
    # Generate realistic variations
    np.random.seed(hash(protocol_name) % 2**32)
    risk_variation = np.random.normal(0, 0.3, len(dates))
    apy_variation = np.random.normal(0, 0.5, len(dates))
    
    df = pd.DataFrame({
        'date': dates,
        'risk_score': np.clip(base_risk + risk_variation, 1, 10),
        'apy': np.clip(base_apy + apy_variation, 0, 20)
    })
    
    return df

def get_risk_color(score):
    """Return color based on risk score"""
    if score >= 8:
        return "#2ca02c"  # Green
    elif score >= 5:
        return "#ff7f0e"  # Orange
    else:
        return "#d62728"  # Red

def get_risk_label(score):
    """Return risk label based on score"""
    if score >= 8:
        return "Low Risk"
    elif score >= 5:
        return "Medium Risk"
    else:
        return "High Risk"

# Main app
def main():
    # Header
    st.markdown('<h1 class="main-header">🛡️ SafeYield</h1>', unsafe_allow_html=True)
    st.markdown('<p class="tagline">See the Real Risk Before You Invest</p>', unsafe_allow_html=True)
    
    # Sidebar navigation
    st.sidebar.title("Navigation")
    page = st.sidebar.radio(
        "Select Page",
        ["📊 Dashboard", "🔍 Protocol Deep Dive", "⚡ Yield Optimizer", "📈 Market Analytics", "🔔 Risk Alerts"]
    )
    
    # Load protocol data
    protocols = generate_protocol_data()
    
    # Page routing
    if page == "📊 Dashboard":
        dashboard_page(protocols)
    elif page == "🔍 Protocol Deep Dive":
        protocol_deepdive_page(protocols)
    elif page == "⚡ Yield Optimizer":
        yield_optimizer_page(protocols)
    elif page == "📈 Market Analytics":
        market_analytics_page(protocols)
    elif page == "🔔 Risk Alerts":
        risk_alerts_page(protocols)

def dashboard_page(protocols):
    """Main dashboard with all protocols"""
    st.header("Protocol Risk Dashboard")
    st.markdown("Live risk scores for top DeFi protocols, updated every 6 hours")
    
    # Summary metrics
    col1, col2, col3, col4 = st.columns(4)
    
    total_protocols = len(protocols)
    avg_risk = np.mean([p['risk_score'] for p in protocols.values()])
    low_risk_count = sum(1 for p in protocols.values() if p['risk_score'] >= 8)
    total_tvl = sum(p['tvl'] for p in protocols.values())
    
    with col1:
        st.metric("Total Protocols Tracked", total_protocols)
    with col2:
        st.metric("Average Risk Score", f"{avg_risk:.1f}/10")
    with col3:
        st.metric("Low Risk Protocols", low_risk_count)
    with col4:
        st.metric("Total TVL Tracked", f"${total_tvl/1e9:.1f}B")
    
    st.markdown("---")
    
    # Filter options
    col1, col2, col3 = st.columns(3)
    with col1:
        category_filter = st.multiselect(
            "Filter by Category",
            options=list(set(p['category'] for p in protocols.values())),
            default=list(set(p['category'] for p in protocols.values()))
        )
    with col2:
        risk_filter = st.select_slider(
            "Minimum Risk Score",
            options=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
            value=1
        )
    with col3:
        sort_by = st.selectbox(
            "Sort By",
            ["Risk Score (High to Low)", "Risk Score (Low to High)", "APY (High to Low)", "TVL (High to Low)"]
        )
    
    # Filter and sort protocols
    filtered_protocols = {
        name: data for name, data in protocols.items()
        if data['category'] in category_filter and data['risk_score'] >= risk_filter
    }
    
    # Sort
    if sort_by == "Risk Score (High to Low)":
        sorted_protocols = dict(sorted(filtered_protocols.items(), key=lambda x: x[1]['risk_score'], reverse=True))
    elif sort_by == "Risk Score (Low to High)":
        sorted_protocols = dict(sorted(filtered_protocols.items(), key=lambda x: x[1]['risk_score']))
    elif sort_by == "APY (High to Low)":
        sorted_protocols = dict(sorted(filtered_protocols.items(), key=lambda x: x[1]['apy'], reverse=True))
    else:
        sorted_protocols = dict(sorted(filtered_protocols.items(), key=lambda x: x[1]['tvl'], reverse=True))
    
    # Display protocol cards
    st.subheader(f"Showing {len(sorted_protocols)} protocols")
    
    # Create cards in a grid layout
    cols_per_row = 2
    protocols_list = list(sorted_protocols.items())
    
    for i in range(0, len(protocols_list), cols_per_row):
        cols = st.columns(cols_per_row)
        for j, col in enumerate(cols):
            if i + j < len(protocols_list):
                name, data = protocols_list[i + j]
                with col:
                    display_protocol_card(name, data)

def display_protocol_card(name, data):
    """Display a single protocol card"""
    risk_color = get_risk_color(data['risk_score'])
    risk_label = get_risk_label(data['risk_score'])
    
    with st.container():
        st.markdown(f"""
        <div style="border: 2px solid {risk_color}; border-radius: 10px; padding: 1rem; margin-bottom: 1rem; background-color: white;">
            <h3 style="margin: 0; color: #333;">{name}</h3>
            <p style="margin: 0.2rem 0; color: #666; font-size: 0.9rem;">{data['category']} • {data['chain']}</p>
        </div>
        """, unsafe_allow_html=True)
        
        col1, col2 = st.columns(2)
        with col1:
            st.metric("Risk Score", f"{data['risk_score']}/10", help=risk_label)
            st.metric("APY", f"{data['apy']:.2f}%")
        with col2:
            st.metric("TVL", f"${data['tvl']/1e9:.2f}B")
            st.metric("Age", f"{data['protocol_age']} months")
        
        # Progress bars for key metrics
        st.markdown("**Security Metrics:**")
        st.progress(data['audit_score']/10, text=f"Audit Quality: {data['audit_score']}/10")
        st.progress(data['team_transparency']/10, text=f"Team Transparency: {data['team_transparency']}/10")
        
        if st.button(f"View Details", key=f"btn_{name}"):
            st.session_state['selected_protocol'] = name
            st.rerun()

def protocol_deepdive_page(protocols):
    """Detailed view of a single protocol"""
    st.header("Protocol Deep Dive")
    
    # Protocol selector
    selected = st.selectbox(
        "Select Protocol",
        options=list(protocols.keys()),
        index=list(protocols.keys()).index(st.session_state.get('selected_protocol', 'Aave'))
    )
    
    data = protocols[selected]
    
    # Header with key metrics
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("Risk Score", f"{data['risk_score']}/10", help=get_risk_label(data['risk_score']))
    with col2:
        st.metric("Current APY", f"{data['apy']:.2f}%")
    with col3:
        st.metric("Total Value Locked", f"${data['tvl']/1e9:.2f}B")
    with col4:
        st.metric("Protocol Age", f"{data['protocol_age']} months")
    
    st.markdown("---")
    
    # Risk breakdown
    st.subheader("🔍 Risk Score Breakdown")
    
    col1, col2 = st.columns([1, 1])
    
    with col1:
        # Radar chart for risk components
        categories = ['Audit\nQuality', 'TVL\nStability', 'Protocol\nAge', 
                     'Team\nTransparency', 'Insurance', 'Exploit\nHistory', 'Admin Key\nSafety']
        values = [
            data['audit_score'],
            data['tvl_stability'],
            min(data['protocol_age']/10, 10),  # Scale to 10
            data['team_transparency'],
            data['insurance'],
            data['exploit_history'],
            data['admin_key_safety']
        ]
        
        fig = go.Figure()
        fig.add_trace(go.Scatterpolar(
            r=values,
            theta=categories,
            fill='toself',
            name=selected,
            line_color=get_risk_color(data['risk_score'])
        ))
        
        fig.update_layout(
            polar=dict(
                radialaxis=dict(
                    visible=True,
                    range=[0, 10]
                )
            ),
            showlegend=False,
            height=400
        )
        
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        st.markdown("**Weighted Components:**")
        
        components = {
            'Audit Quality (25%)': (data['audit_score'], 0.25),
            'TVL Stability (20%)': (data['tvl_stability'], 0.20),
            'Protocol Age (15%)': (min(data['protocol_age']/10, 10), 0.15),
            'Team Transparency (15%)': (data['team_transparency'], 0.15),
            'Insurance Coverage (10%)': (data['insurance'], 0.10),
            'Exploit History (10%)': (data['exploit_history'], 0.10),
            'Admin Key Safety (5%)': (data['admin_key_safety'], 0.05)
        }
        
        for component, (score, weight) in components.items():
            contribution = score * weight
            st.metric(
                component,
                f"{score:.1f}/10",
                delta=f"+{contribution:.2f} to final score"
            )
    
    st.markdown("---")
    
    # Smart Contract Analysis
    st.subheader("🔐 Smart Contract Security")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("**Audit Information:**")
        st.info(f"✅ Audited by: {data['audited_by']}")
        st.info(f"📅 Last Audit: {data['last_audit']}")
        
        # Security badges
        st.markdown("**Security Badges:**")
        if data['audit_score'] >= 8:
            st.success("✓ Multiple Professional Audits")
        if data['admin_key_safety'] >= 7:
            st.success("✓ Time-locked Admin Keys")
        if data['insurance'] >= 6:
            st.success("✓ Insurance Coverage Available")
        if data['exploit_history'] >= 8:
            st.success("✓ No Major Exploits")
    
    with col2:
        st.markdown("**Risk Factors:**")
        if data['audit_score'] < 8:
            st.warning("⚠️ Limited audit coverage")
        if data['tvl_stability'] < 7:
            st.warning("⚠️ TVL volatility detected")
        if data['protocol_age'] < 12:
            st.warning("⚠️ Relatively new protocol")
        if data['team_transparency'] < 7:
            st.warning("⚠️ Limited team transparency")
        
        if all([
            data['audit_score'] >= 8,
            data['tvl_stability'] >= 7,
            data['protocol_age'] >= 12,
            data['team_transparency'] >= 7
        ]):
            st.success("✅ No major risk factors identified")
    
    st.markdown("---")
    
    # Historical performance
    st.subheader("📈 Historical Performance (6 Months)")
    
    hist_data = generate_historical_data(selected, months=6)
    
    fig = go.Figure()
    
    fig.add_trace(go.Scatter(
        x=hist_data['date'],
        y=hist_data['risk_score'],
        name='Risk Score',
        line=dict(color=get_risk_color(data['risk_score']), width=2),
        yaxis='y'
    ))
    
    fig.add_trace(go.Scatter(
        x=hist_data['date'],
        y=hist_data['apy'],
        name='APY %',
        line=dict(color='#9467bd', width=2),
        yaxis='y2'
    ))
    
    fig.update_layout(
        title=f"{selected} - Risk Score & APY Trends",
        xaxis=dict(title='Date'),
        yaxis=dict(
            title='Risk Score',
            titlefont=dict(color=get_risk_color(data['risk_score'])),
            tickfont=dict(color=get_risk_color(data['risk_score'])),
            range=[0, 10]
        ),
        yaxis2=dict(
            title='APY %',
            titlefont=dict(color='#9467bd'),
            tickfont=dict(color='#9467bd'),
            anchor='x',
            overlaying='y',
            side='right'
        ),
        hovermode='x unified',
        height=400
    )
    
    st.plotly_chart(fig, use_container_width=True)
    
    # Stats
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("Avg Risk (6m)", f"{hist_data['risk_score'].mean():.2f}")
    with col2:
        st.metric("Avg APY (6m)", f"{hist_data['apy'].mean():.2f}%")
    with col3:
        risk_volatility = hist_data['risk_score'].std()
        st.metric("Risk Volatility", f"{risk_volatility:.2f}", 
                 delta="Lower is better", delta_color="inverse")

def yield_optimizer_page(protocols):
    """Personalized yield optimizer based on risk tolerance"""
    st.header("⚡ Personalized Yield Optimizer")
    st.markdown("Get a customized portfolio allocation based on your risk profile")
    
    # User inputs
    col1, col2, col3 = st.columns(3)
    
    with col1:
        investment_amount = st.number_input(
            "Investment Amount ($)",
            min_value=100,
            max_value=1000000,
            value=10000,
            step=1000
        )
    
    with col2:
        risk_tolerance = st.select_slider(
            "Risk Tolerance",
            options=["Conservative", "Moderate", "Aggressive"],
            value="Moderate"
        )
    
    with col3:
        time_horizon = st.selectbox(
            "Time Horizon",
            ["1 Month", "3 Months", "6 Months", "1 Year"]
        )
    
    # Risk tolerance thresholds
    risk_thresholds = {
        "Conservative": 8.0,
        "Moderate": 6.5,
        "Aggressive": 5.0
    }
    
    min_risk = risk_thresholds[risk_tolerance]
    
    # Filter protocols by risk tolerance
    eligible_protocols = {
        name: data for name, data in protocols.items()
        if data['risk_score'] >= min_risk
    }
    
    if st.button("🎯 Generate Optimal Portfolio", type="primary"):
        st.markdown("---")
        st.subheader("Your Recommended Portfolio")
        
        if not eligible_protocols:
            st.error("No protocols meet your risk criteria. Try adjusting your risk tolerance.")
            return
        
        # Sort by risk-adjusted yield (APY / (10 - risk_score))
        sorted_protocols = sorted(
            eligible_protocols.items(),
            key=lambda x: x[1]['apy'] / (11 - x[1]['risk_score']),
            reverse=True
        )
        
        # Select top protocols
        num_protocols = min(4 if risk_tolerance == "Conservative" else 5, len(sorted_protocols))
        selected_protocols = sorted_protocols[:num_protocols]
        
        # Calculate allocations (weighted by risk score for conservative, by APY for aggressive)
        if risk_tolerance == "Conservative":
            weights = [p[1]['risk_score'] for p in selected_protocols]
        elif risk_tolerance == "Moderate":
            weights = [p[1]['risk_score'] * p[1]['apy'] for p in selected_protocols]
        else:
            weights = [p[1]['apy'] for p in selected_protocols]
        
        total_weight = sum(weights)
        allocations = [w / total_weight for w in weights]
        
        # Display allocation
        col1, col2 = st.columns([1, 1])
        
        with col1:
            # Pie chart
            fig = go.Figure(data=[go.Pie(
                labels=[p[0] for p in selected_protocols],
                values=allocations,
                hole=0.4,
                marker=dict(colors=[get_risk_color(p[1]['risk_score']) for p in selected_protocols])
            )])
            
            fig.update_layout(
                title="Portfolio Allocation",
                height=400
            )
            
            st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            st.markdown("**Allocation Details:**")
            
            total_apy = 0
            avg_risk = 0
            
            for (name, data), allocation in zip(selected_protocols, allocations):
                amount = investment_amount * allocation
                total_apy += data['apy'] * allocation
                avg_risk += data['risk_score'] * allocation
                
                st.markdown(f"""
                **{name}** - {allocation*100:.1f}%
                - Amount: ${amount:,.0f}
                - Risk: {data['risk_score']}/10
                - APY: {data['apy']:.2f}%
                """)
        
        st.markdown("---")
        
        # Summary metrics
        st.subheader("Portfolio Summary")
        
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.metric("Expected Annual Yield", f"{total_apy:.2f}%")
        with col2:
            annual_return = investment_amount * (total_apy / 100)
            st.metric("Expected Annual Return", f"${annual_return:,.0f}")
        with col3:
            st.metric("Portfolio Risk Score", f"{avg_risk:.1f}/10")
        with col4:
            diversification = len(selected_protocols)
            st.metric("Diversification", f"{diversification} protocols")
        
        # Risk analysis
        st.markdown("---")
        st.subheader("Risk Analysis")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("**Portfolio Strengths:**")
            st.success(f"✅ {get_risk_label(avg_risk)} overall portfolio")
            st.success(f"✅ Diversified across {diversification} protocols")
            st.success(f"✅ Average protocol age: {np.mean([p[1]['protocol_age'] for p in selected_protocols]):.0f} months")
        
        with col2:
            st.markdown("**Worst-Case Scenario:**")
            
            # Assume worst case: 1 protocol fails (lose that allocation)
            worst_allocation = max(allocations)
            worst_case_loss = investment_amount * worst_allocation
            
            st.warning(f"⚠️ If one protocol fails: -${worst_case_loss:,.0f} ({worst_allocation*100:.1f}%)")
            st.info(f"💡 Remaining portfolio value: ${investment_amount - worst_case_loss:,.0f}")
            st.info(f"💡 Still earning ~{total_apy * (1-worst_allocation):.2f}% on remaining funds")
        
        # Comparison with alternatives
        st.markdown("---")
        st.subheader("Comparison with Alternatives")
        
        comparison_data = {
            'Strategy': ['Your Portfolio', 'Traditional Savings (0.5%)', 'Stablecoin on CEX (2%)', 'Single Protocol (Highest APY)'],
            'Expected Return': [
                total_apy,
                0.5,
                2.0,
                max(p[1]['apy'] for p in selected_protocols)
            ],
            'Risk Level': [
                avg_risk,
                9.5,
                7.0,
                min(p[1]['risk_score'] for p in selected_protocols)
            ]
        }
        
        df_comparison = pd.DataFrame(comparison_data)
        
        # Create comparison chart
        fig = go.Figure()
        
        fig.add_trace(go.Bar(
            name='Expected Return %',
            x=df_comparison['Strategy'],
            y=df_comparison['Expected Return'],
            marker_color='lightblue'
        ))
        
        fig.add_trace(go.Scatter(
            name='Risk Score',
            x=df_comparison['Strategy'],
            y=df_comparison['Risk Level'],
            yaxis='y2',
            mode='lines+markers',
            marker=dict(size=10, color='red'),
            line=dict(width=3)
        ))
        
        fig.update_layout(
            title='Return vs Risk Comparison',
            xaxis=dict(title='Strategy'),
            yaxis=dict(title='Expected Return (%)', side='left'),
            yaxis2=dict(title='Risk Score', overlaying='y', side='right', range=[0, 10]),
            barmode='group',
            height=400
        )
        
        st.plotly_chart(fig, use_container_width=True)

def market_analytics_page(protocols):
    """Market-wide analytics and insights"""
    st.header("📈 Market Analytics")
    st.markdown("DeFi market overview and trends")
    
    # Convert to DataFrame
    df = pd.DataFrame([
        {
            'Protocol': name,
            'Risk Score': data['risk_score'],
            'APY': data['apy'],
            'TVL': data['tvl'],
            'Category': data['category'],
            'Age': data['protocol_age']
        }
        for name, data in protocols.items()
    ])
    
    # Market overview
    col1, col2, col3 = st.columns(3)
    
    with col1:
        total_tvl = df['TVL'].sum()
        st.metric("Total Market TVL", f"${total_tvl/1e9:.2f}B")
    
    with col2:
        avg_apy = df['APY'].mean()
        st.metric("Average APY", f"{avg_apy:.2f}%")
    
    with col3:
        avg_risk = df['Risk Score'].mean()
        st.metric("Average Risk Score", f"{avg_risk:.1f}/10")
    
    st.markdown("---")
    
    # Risk vs Reward scatter
    st.subheader("Risk vs Reward Analysis")
    
    fig = px.scatter(
        df,
        x='Risk Score',
        y='APY',
        size='TVL',
        color='Category',
        hover_name='Protocol',
        title='Protocol Risk vs APY (bubble size = TVL)',
        labels={'Risk Score': 'Risk Score (1-10)', 'APY': 'APY (%)'},
        height=500
    )
    
    # Add ideal zone annotation
    fig.add_shape(
        type="rect",
        x0=8, y0=3, x1=10, y1=10,
        line=dict(color="green", width=2, dash="dash"),
        fillcolor="green",
        opacity=0.1
    )
    
    fig.add_annotation(
        x=9, y=9,
        text="Ideal Zone<br>(High Safety, Good Yield)",
        showarrow=False,
        font=dict(size=12, color="green")
    )
    
    st.plotly_chart(fig, use_container_width=True)
    
    st.markdown("---")
    
    # Category analysis
    st.subheader("Analysis by Category")
    
    col1, col2 = st.columns(2)
    
    with col1:
        # TVL by category
        category_tvl = df.groupby('Category')['TVL'].sum().sort_values(ascending=False)
        
        fig = go.Figure(data=[go.Bar(
            x=category_tvl.index,
            y=category_tvl.values / 1e9,
            marker_color='lightblue'
        )])
        
        fig.update_layout(
            title='TVL by Category',
            xaxis_title='Category',
            yaxis_title='TVL (Billions $)',
            height=400
        )
        
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        # Average metrics by category
        category_stats = df.groupby('Category').agg({
            'Risk Score': 'mean',
            'APY': 'mean'
        }).round(2)
        
        fig = go.Figure()
        
        fig.add_trace(go.Bar(
            name='Avg Risk Score',
            x=category_stats.index,
            y=category_stats['Risk Score'],
            marker_color='coral'
        ))
        
        fig.add_trace(go.Bar(
            name='Avg APY',
            x=category_stats.index,
            y=category_stats['APY'],
            marker_color='lightgreen'
        ))
        
        fig.update_layout(
            title='Average Risk Score & APY by Category',
            xaxis_title='Category',
            yaxis_title='Score / Percentage',
            barmode='group',
            height=400
        )
        
        st.plotly_chart(fig, use_container_width=True)
    
    st.markdown("---")
    
    # Detailed table
    st.subheader("Detailed Protocol Comparison")
    
    # Format the dataframe
    df_display = df.copy()
    df_display['TVL'] = df_display['TVL'].apply(lambda x: f"${x/1e9:.2f}B")
    df_display['APY'] = df_display['APY'].apply(lambda x: f"{x:.2f}%")
    df_display['Risk Score'] = df_display['Risk Score'].apply(lambda x: f"{x:.1f}/10")
    df_display['Age'] = df_display['Age'].apply(lambda x: f"{x} months")
    
    st.dataframe(
        df_display,
        hide_index=True,
        use_container_width=True
    )

def risk_alerts_page(protocols):
    """Risk monitoring and alerts"""
    st.header("🔔 Risk Alerts & Monitoring")
    st.markdown("Real-time monitoring and alerts for your watched protocols")
    
    # Alert settings
    st.subheader("Alert Configuration")
    
    col1, col2 = st.columns(2)
    
    with col1:
        watched_protocols = st.multiselect(
            "Select Protocols to Monitor",
            options=list(protocols.keys()),
            default=['Aave', 'Compound', 'Curve Finance']
        )
    
    with col2:
        alert_threshold = st.slider(
            "Alert when risk score drops below:",
            min_value=1.0,
            max_value=10.0,
            value=7.0,
            step=0.5
        )
    
    st.markdown("---")
    
    # Simulated alerts (in a real app, these would be based on actual changes)
    st.subheader("Recent Alerts (Last 7 Days)")
    
    # Generate sample alerts
    alerts = [
        {
            'date': (datetime.now() - timedelta(days=1)).strftime('%Y-%m-%d %H:%M'),
            'protocol': 'Yearn Finance',
            'type': 'TVL Drop',
            'severity': 'Medium',
            'message': 'TVL decreased by 15% in the last 24 hours',
            'old_risk': 7.2,
            'new_risk': 6.8
        },
        {
            'date': (datetime.now() - timedelta(days=3)).strftime('%Y-%m-%d %H:%M'),
            'protocol': 'Convex Finance',
            'type': 'Smart Contract',
            'severity': 'Low',
            'message': 'New audit completed with minor findings',
            'old_risk': 6.3,
            'new_risk': 6.5
        },
        {
            'date': (datetime.now() - timedelta(days=5)).strftime('%Y-%m-%d %H:%M'),
            'protocol': 'Balancer',
            'type': 'Market Activity',
            'severity': 'Low',
            'message': 'Unusual increase in transaction volume detected',
            'old_risk': 7.2,
            'new_risk': 7.2
        }
    ]
    
    for alert in alerts:
        severity_color = {
            'High': '🔴',
            'Medium': '🟡',
            'Low': '🟢'
        }
        
        with st.expander(f"{severity_color[alert['severity']]} {alert['protocol']} - {alert['type']} ({alert['date']})"):
            st.write(alert['message'])
            
            col1, col2, col3 = st.columns(3)
            with col1:
                st.metric("Previous Risk", f"{alert['old_risk']}/10")
            with col2:
                st.metric("Current Risk", f"{alert['new_risk']}/10", 
                         delta=f"{alert['new_risk'] - alert['old_risk']:.1f}")
            with col3:
                st.metric("Severity", alert['severity'])
    
    st.markdown("---")
    
    # Protocol health monitor
    st.subheader("Protocol Health Monitor")
    
    if watched_protocols:
        for protocol_name in watched_protocols:
            data = protocols[protocol_name]
            
            with st.container():
                col1, col2, col3, col4 = st.columns([2, 1, 1, 1])
                
                with col1:
                    st.markdown(f"### {protocol_name}")
                
                with col2:
                    risk_color = get_risk_color(data['risk_score'])
                    st.markdown(f"**Risk:** <span style='color: {risk_color}; font-size: 1.2rem;'>{data['risk_score']}/10</span>", 
                               unsafe_allow_html=True)
                
                with col3:
                    st.metric("APY", f"{data['apy']:.2f}%")
                
                with col4:
                    if data['risk_score'] >= alert_threshold:
                        st.success("✅ Healthy")
                    else:
                        st.warning("⚠️ Below threshold")
                
                # Health indicators
                col1, col2, col3 = st.columns(3)
                
                with col1:
                    st.progress(data['audit_score']/10, text=f"Audit: {data['audit_score']}/10")
                
                with col2:
                    st.progress(data['tvl_stability']/10, text=f"TVL Stability: {data['tvl_stability']}/10")
                
                with col3:
                    st.progress(data['exploit_history']/10, text=f"Security History: {data['exploit_history']}/10")
                
                st.markdown("---")
    else:
        st.info("👆 Select protocols above to monitor their health")
    
    # Alert preferences
    st.subheader("Notification Preferences")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.checkbox("Email notifications", value=True)
        st.checkbox("In-app notifications", value=True)
    
    with col2:
        st.checkbox("TVL changes > 20%", value=True)
        st.checkbox("Risk score changes > 1 point", value=True)
        st.checkbox("New audit reports", value=True)
        st.checkbox("Smart contract upgrades", value=False)
    
    if st.button("💾 Save Alert Settings", type="primary"):
        st.success("✅ Alert settings saved successfully!")

# Run the app
if __name__ == "__main__":
    main()

# SafeYield - DeFi Risk Intelligence Platform

**Tagline:** See the Real Risk Before You Invest

## Overview

SafeYield is a DeFi risk-scoring platform that helps risk-averse investors find the safest stablecoin yield opportunities by analyzing smart contract risks, protocol health, and historical stability across 50+ DeFi protocols.

## Features

### 1. 📊 Protocol Dashboard
- Live risk scores (1-10) for major DeFi protocols
- Filter by category, minimum risk score
- Sort by risk, APY, or TVL
- Visual protocol cards with key metrics

### 2. 🔍 Protocol Deep Dive
- Detailed risk score breakdown
- Radar chart showing all risk components
- Smart contract security analysis
- 6-month historical performance charts
- Audit information and security badges

### 3. ⚡ Yield Optimizer
- Personalized portfolio recommendations
- Based on risk tolerance (Conservative/Moderate/Aggressive)
- Optimal allocation across multiple protocols
- Expected returns and worst-case scenarios
- Comparison with traditional alternatives

### 4. 📈 Market Analytics
- Market-wide TVL and APY statistics
- Risk vs Reward scatter plot analysis
- Category-based breakdowns
- Detailed protocol comparison table

### 5. 🔔 Risk Alerts
- Monitor selected protocols
- Configurable alert thresholds
- Simulated recent alerts
- Protocol health indicators
- Notification preferences

## Installation

### Prerequisites
- Python 3.8 or higher
- pip package manager

### Setup Instructions

1. **Clone or download the files**
   - `safeyield_app.py` - Main application
   - `requirements.txt` - Dependencies

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application**
   ```bash
   streamlit run safeyield_app.py
   ```

4. **Open in browser**
   - The app will automatically open in your default browser
   - Default URL: `http://localhost:8501`

## Usage Guide

### Navigation
Use the sidebar to navigate between different pages:
- **Dashboard**: Overview of all protocols
- **Protocol Deep Dive**: Detailed analysis of individual protocols
- **Yield Optimizer**: Get personalized recommendations
- **Market Analytics**: Market-wide insights
- **Risk Alerts**: Set up monitoring

### Getting Started

1. **Explore the Dashboard**
   - View all protocols with their risk scores
   - Use filters to narrow down options
   - Click "View Details" to see more information

2. **Use the Yield Optimizer**
   - Enter your investment amount
   - Select your risk tolerance
   - Choose your time horizon
   - Click "Generate Optimal Portfolio"

3. **Deep Dive into Protocols**
   - Select any protocol to see detailed analysis
   - View risk component breakdown
   - Check historical performance

4. **Monitor Your Protocols**
   - Go to Risk Alerts page
   - Select protocols to watch
   - Set alert thresholds
   - Configure notification preferences

## Data & Methodology

### Risk Scoring Algorithm

The risk score (1-10 scale) is calculated using a weighted composite of 7 factors:

```
Risk Score = 
  25% - Audit Quality (presence, recency, findings)
  20% - TVL Stability (trend analysis)
  15% - Protocol Age (longer = safer)
  15% - Team Transparency (doxxed, public)
  10% - Insurance Coverage (Nexus Mutual, etc.)
  10% - Exploit History (past incidents)
  5%  - Admin Key Safety (timelocks, multisig)
```

### Data Sources (in production version)
- DefiLlama API - TVL and yield rates
- CertiK / Immunefi - Audit information
- Etherscan API - Smart contract verification
- The Graph - On-chain protocol data

**Note:** This prototype uses simulated data for demonstration purposes.

## Technical Stack

- **Frontend**: Streamlit
- **Visualization**: Plotly
- **Data Processing**: Pandas, NumPy
- **Language**: Python 3.8+

## Prototype Limitations

This is an MVP prototype with the following limitations:

1. **Simulated Data**: All protocol data is generated for demonstration
2. **Static Protocols**: Fixed list of 10 protocols
3. **No Real API Integration**: Would require API keys and data sources
4. **No User Accounts**: No login or saved preferences
5. **No Real Alerts**: Alerts are simulated examples

## Future Enhancements

### Phase 2 (Production)
- [ ] Real-time API integration with DeFi protocols
- [ ] User authentication and saved portfolios
- [ ] Email/SMS alert system
- [ ] Multi-chain support (Polygon, BSC, Arbitrum)
- [ ] Historical data storage in database

### Phase 3 (Scale)
- [ ] Mobile app (React Native)
- [ ] Direct wallet integration
- [ ] Social features (community ratings)
- [ ] Premium tier with advanced analytics
- [ ] API for institutional clients

## Presentation Tips

When demoing this app:

1. **Start with Dashboard** - Show the overview and filtering
2. **Deep Dive on Aave** - Best example with high risk score
3. **Run Yield Optimizer** - Use $10,000, Moderate risk to show recommendations
4. **Show Historical Charts** - Demonstrate data visualization
5. **Explain Methodology** - Walk through risk score breakdown

## Troubleshooting

### Common Issues

**App won't start:**
- Ensure all dependencies are installed: `pip install -r requirements.txt`
- Check Python version: `python --version` (should be 3.8+)

**Charts not displaying:**
- Plotly may need update: `pip install --upgrade plotly`

**Port already in use:**
- Run on different port: `streamlit run safeyield_app.py --server.port 8502`

## Customization

### Adding New Protocols

Edit the `generate_protocol_data()` function in `safeyield_app.py`:

```python
'New Protocol Name': {
    'risk_score': 7.5,
    'apy': 5.0,
    'tvl': 1000000000,
    # ... other fields
}
```

### Changing Risk Algorithm Weights

Modify the weights in the PRD documentation and update the risk score calculation display.

### Styling

Edit the CSS in the `st.markdown()` section at the top of the file to change colors, fonts, etc.

## License

This is an educational project for NEOMA MSc Fintech & DeFi course.

## Contact

For questions about this project:
- [Your Team Name]
- [Team Member Names]
- [Contact Email]

## Acknowledgments

- NEOMA Business School - MSc Fintech & DeFi Program
- Streamlit Documentation
- DeFi community for inspiration

---

**Disclaimer**: This is a prototype for educational purposes. Not financial advice. Always do your own research before investing.

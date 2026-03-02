# SKU Sales Dashboard 2025-26

A comprehensive, interactive dashboard for analyzing SKU-wise sales data across different regions and parties.

## 🚀 Features

### 📊 **Key Performance Indicators**
- Total Sales with percentage comparison
- Total Parties count with delta indicators
- Average Sale per Party
- Total Units sold

### 🔍 **Advanced Filtering**
- State selection dropdown
- Dynamic Town filter (based on selected state)
- Sales amount range slider
- Real-time filter updates

### 📈 **Multiple Chart Types**
1. **Sales by State** - Bar chart with color gradients and value labels
2. **Top 10 Parties** - Horizontal bar chart with performance metrics
3. **Top 10 SKUs by Sales Amount** - Vertical bar chart
4. **Top 10 SKUs by Units** - Vertical bar chart
5. **Sales Distribution** - Histogram with statistical insights
6. **State-Town Heatmap** - Density heatmap for geographic analysis

### 💡 **Business Intelligence**
- High performers identification (>75th percentile)
- Market concentration analysis (Top 10%)
- Average deal size metrics
- Regional performance summary table

### 📋 **Data Management**
- Search functionality across parties, towns, and states
- Multiple export options (CSV, Excel, Summary Report)
- Detailed statistics with expandable sections
- Customizable column display

## 🛠️ Setup Instructions

### Prerequisites
- Python 3.8 or higher
- pip package manager

### Installation

1. **Clone or download the project files**
2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the dashboard:**
   ```bash
   streamlit run dashboard.py
   ```

### Data Requirements
- Ensure the Excel file `REGION & SKU WISE SALE(2025-2026) Primary.xlsx` is in the same directory as `dashboard.py`
- The Excel file should have the following structure:
  - Header row at row 3 (index 2)
  - Columns: S.NO., PARTY NAME, TOWN, STATE, SKU categories, TOTAL AMOUNT

## 📊 Dashboard Sections

### 1. **Header & Controls**
- Refresh button to reload data
- Dataset information display

### 2. **Sidebar Filters**
- State selection
- Dynamic town filtering
- Sales range slider
- Reset filters button
- Filter summary display

### 3. **KPI Metrics**
- Real-time performance indicators
- Comparison metrics
- Delta indicators

### 4. **Visual Analytics**
- Interactive charts with hover effects
- Color-coded performance metrics
- Value labels on charts

### 5. **Business Insights**
- Performance categorization
- Market analysis metrics
- Regional performance summary

### 6. **Detailed Data**
- Searchable data table
- Export functionality
- Summary statistics

## 🎯 Usage Tips

1. **Use filters** to focus on specific regions or performance ranges
2. **Hover over charts** to see detailed values
3. **Search** for specific parties, towns, or states
4. **Export data** in your preferred format
5. **Refresh data** when the Excel file is updated

## 📁 File Structure

```
SKU_2025-26/
├── dashboard.py                 # Main dashboard application
├── requirements.txt            # Python dependencies
├── README.md                   # This file
└── REGION & SKU WISE SALE(2025-2026) Primary.xlsx  # Data file
```

## 🔧 Customization

### Adding New Charts
To add new visualizations, modify the `dashboard.py` file in the "Charts Section" area.

### Updating Filters
To add new filtering options, modify the "Sidebar Filters" section.

### Changing KPIs
To customize KPI calculations, update the "KPI Metrics" section.

## 🐛 Troubleshooting

### Common Issues

1. **"Excel file not found"**
   - Ensure the Excel file is in the same directory
   - Check the file name matches exactly

2. **"Data loading error"**
   - Verify the Excel file structure
   - Check for corrupted data

3. **"Package not found"**
   - Run `pip install -r requirements.txt`
   - Ensure Python 3.8+ is installed

4. **"Dashboard not loading"**
   - Check console for error messages
   - Verify all dependencies are installed

## 📞 Support

For issues or questions:
1. Check the troubleshooting section
2. Verify data file format
3. Ensure all dependencies are installed

## 🔄 Updates

The dashboard automatically:
- Caches data for better performance
- Refreshes data when the refresh button is clicked
- Updates metrics based on applied filters

---

**SKU Sales Dashboard 2025-26** | Built with Streamlit, Plotly, and Pandas

# 🌱 Cloud Carbon Emissions Calculator

A modern Streamlit web application to calculate the carbon footprint of cloud computing resources with interactive visualizations and detailed breakdowns.

## 🚀 Quick Start

### Prerequisites
- Python 3.7 or higher
- pip package manager

### Installation & Running

1. **Clone or download this project**

2. **Install dependencies:**
```bash
pip install -r requirements.txt
```

3. **Run the Streamlit app:**
```bash
python -m streamlit run app.py
```

4. **Open your browser** and go to `http://localhost:8501`

## 🎯 Features

### 📊 Interactive Input Form
- **Cloud Provider Selection**: AWS, Azure, GCP, Other
- **Infrastructure Configuration**: Region, instance type, vCPUs, memory
- **Usage Parameters**: CPU utilization slider, hours of usage, storage, data transfer
- **Advanced Options**: Include embodied emissions checkbox

### 🧮 Real-time Calculations
- **Energy Consumption**: Total kWh calculation
- **CO₂ Emissions**: Carbon footprint in kg CO₂e
- **Component Breakdown**: Compute, storage, network, embodied emissions
- **Offset Calculations**: Trees needed to offset emissions

### 📈 Visualizations
- **Pie Charts**: Emissions distribution by category
- **Bar Charts**: Component-wise emissions comparison
- **Comparison Charts**: With/without embodied emissions
- **Detailed Tables**: Energy and emissions breakdown

### 🔄 Advanced Features
- **Embodied Emissions**: Manufacturing and disposal carbon footprint
- **Percentage Analysis**: Component contribution analysis
- **Impact Assessment**: Emissions increase with embodied carbon
- **Responsive Design**: Works on desktop and mobile

## 🏗️ Architecture

### File Structure
```
├── app.py              # Main Streamlit application
├── requirements.txt    # Python dependencies
└── README.md          # This file
```

### Dependencies
- **Streamlit**: Web application framework
- **Plotly**: Interactive visualizations
- **Pandas**: Data manipulation and analysis

## 🧮 Calculation Methodology

### Core Formula
```
kWh = (Power[W] × Utilization × Hours × PUE) / 1000
CO₂e = kWh × Carbon Intensity[kg/kWh]
```

### Default Parameters
| Parameter | Value | Description |
|-----------|-------|-------------|
| Power per vCPU | 50 W | Base power consumption per virtual CPU |
| Memory Power | 0.5 W/GB | Power consumption per GB of memory |
| Storage | 1.5 kWh/TB/month | Energy per TB of storage per month |
| Network | 0.01 kWh/GB | Energy per GB of data transfer |
| PUE | 1.2 | Power Usage Effectiveness factor |
| Carbon Intensity | 0.4 kg CO₂e/kWh | Regional carbon intensity |
| Embodied Emissions | 10 kg CO₂e/instance/month | Manufacturing carbon footprint |

## 🎨 User Interface

### Main Sections
1. **Infrastructure Configuration**: Cloud provider, region, instance details
2. **Usage Parameters**: Utilization, hours, storage, data transfer
3. **Results Display**: Metrics, charts, and detailed breakdowns
4. **Comparison Tools**: Embodied emissions impact analysis

### Interactive Elements
- **Sliders**: CPU utilization (0-100%)
- **Number Inputs**: vCPUs, memory, hours, storage, data transfer
- **Select Boxes**: Cloud provider selection
- **Checkboxes**: Embodied emissions toggle
- **Buttons**: Calculate emissions trigger

## 🚀 Running in Different Environments

### PyCharm
1. **Terminal Method**: Open PyCharm terminal and run `python -m streamlit run app.py`
2. **Run Configuration**: Create Python run configuration with parameters `-m streamlit run app.py`
3. **Right-click**: Right-click on `app.py` and select "Run 'app'"

### Command Line
```bash
# Basic run
python -m streamlit run app.py

# With custom port
python -m streamlit run app.py --server.port 8502

# With custom host
python -m streamlit run app.py --server.address 0.0.0.0
```

### Docker (Optional)
```dockerfile
FROM python:3.9-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY app.py .
EXPOSE 8501
CMD ["streamlit", "run", "app.py", "--server.address", "0.0.0.0"]
```

## 📊 Output Examples

### Metrics Display
- **Total Energy**: 45.2 kWh
- **Total CO₂**: 18.08 kg CO₂e
- **Trees to Offset**: 1.1 trees/year

### Visualizations
- **Pie Chart**: Emissions by category (Compute: 85%, Storage: 10%, Network: 5%)
- **Bar Chart**: Component-wise comparison
- **Comparison Chart**: With/without embodied emissions

## 🔧 Customization

### Modifying Default Values
Edit the constants in `app.py`:
```python
POWER_PER_VCPU = 50  # Watts
MEMORY_POWER_PER_GB = 0.5  # Watts
STORAGE_KWH_PER_TB_MONTH = 1.5  # kWh per TB per month
# ... etc
```

### Adding New Providers
Modify the provider list in the selectbox:
```python
provider = st.selectbox(
    "Cloud Provider",
    ["AWS", "Azure", "GCP", "IBM Cloud", "Oracle Cloud", "Other"]
)
```

## 🐛 Troubleshooting

### Common Issues
1. **Streamlit not found**: Use `python -m streamlit run app.py`
2. **Port already in use**: Use `--server.port 8502` to change port
3. **Dependencies missing**: Run `pip install -r requirements.txt`

### Performance Tips
- Use smaller datasets for faster rendering
- Enable caching for repeated calculations
- Optimize visualization complexity

## 📝 Notes

- **Simplified Assumptions**: This calculator uses simplified assumptions for demonstration purposes
- **Production Use**: For production use, consider more detailed carbon intensity data and provider-specific metrics
- **Regional Variations**: Carbon intensity varies by region and should be updated based on actual data
- **Regular Updates**: Keep dependencies updated for security and performance

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## 📄 License

This project is open source and available under the MIT License.

---

**Built with ❤️ using Streamlit, Plotly, and Pandas**

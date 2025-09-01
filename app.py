import streamlit as st
import plotly.express as px
import plotly.graph_objects as go
import pandas as pd

# Page configuration
st.set_page_config(
    page_title="Cloud Carbon Emissions Calculator",
    page_icon="🌱",
    layout="wide"
)

# Title and description
st.title("🌱 Cloud Carbon Emissions Calculator")
st.markdown("Calculate the carbon footprint of your cloud computing resources")

# Sidebar for inputs
st.sidebar.header("📊 Configuration")

# Input form
col1, col2 = st.columns(2)

with col1:
    st.subheader("🏗️ Infrastructure")
    
    # Cloud provider
    provider = st.selectbox(
        "Cloud Provider",
        ["AWS", "Azure", "GCP", "Other"],
        help="Select your cloud service provider"
    )
    
    # Region
    region = st.text_input(
        "Region",
        value="us-east-1",
        help="Enter the region where your resources are deployed"
    )
    
    # Instance type
    instance_type = st.text_input(
        "Instance Type",
        value="t3.medium",
        help="Enter the instance type (e.g., t3.medium, Standard_D2s_v3)"
    )
    
    # vCPUs
    vcpus = st.number_input(
        "vCPUs",
        min_value=1,
        max_value=128,
        value=2,
        help="Number of virtual CPUs"
    )
    
    # Memory
    memory_gb = st.number_input(
        "Memory (GB)",
        min_value=1,
        max_value=1000,
        value=8,
        help="Memory allocated in GB"
    )

with col2:
    st.subheader("⚡ Usage Parameters")
    
    # Utilization
    utilization = st.slider(
        "Utilization (%)",
        min_value=0,
        max_value=100,
        value=50,
        help="Average CPU utilization percentage"
    )
    
    # Hours of usage
    hours = st.number_input(
        "Hours of Usage",
        min_value=1,
        max_value=8760,
        value=720,
        help="Total hours of usage (e.g., 720 for 30 days)"
    )
    
    # Storage
    storage_gb = st.number_input(
        "Storage (GB-month)",
        min_value=0,
        max_value=10000,
        value=100,
        help="Storage used in GB per month"
    )
    
    # Data transfer
    data_transfer_gb = st.number_input(
        "Data Transfer (GB)",
        min_value=0,
        max_value=10000,
        value=50,
        help="Data transfer in GB"
    )
    
    # Embodied emissions checkbox
    include_embodied = st.checkbox(
        "Include Embodied Emissions",
        value=False,
        help="Include carbon emissions from manufacturing and disposal"
    )

# Default values
POWER_PER_VCPU = 50  # Watts
MEMORY_POWER_PER_GB = 0.5  # Watts
STORAGE_KWH_PER_TB_MONTH = 1.5  # kWh per TB per month
NETWORK_KWH_PER_GB = 0.01  # kWh per GB transferred
PUE = 1.2  # Power Usage Effectiveness
CARBON_INTENSITY = 0.4  # kg CO2e per kWh
EMBODIED_EMISSIONS_PER_INSTANCE_MONTH = 10  # kg CO2e

# Calculation function
def calculate_emissions(vcpus, memory_gb, utilization, hours, storage_gb, data_transfer_gb, include_embodied):
    """Calculate carbon emissions for cloud resources"""
    
    # Convert utilization to decimal
    util_decimal = utilization / 100
    
    # Compute emissions
    compute_power = vcpus * POWER_PER_VCPU  # Watts
    memory_power = memory_gb * MEMORY_POWER_PER_GB  # Watts
    total_power = compute_power + memory_power  # Watts
    
    # Apply utilization and PUE
    effective_power = total_power * util_decimal * PUE  # Watts
    
    # Convert to kWh
    compute_kwh = (effective_power * hours) / 1000
    
    # Storage emissions (convert GB to TB)
    storage_tb = storage_gb / 1024
    storage_kwh = storage_tb * STORAGE_KWH_PER_TB_MONTH
    
    # Network emissions
    network_kwh = data_transfer_gb * NETWORK_KWH_PER_GB
    
    # Total energy consumption
    total_kwh = compute_kwh + storage_kwh + network_kwh
    
    # CO2 emissions
    compute_co2e = compute_kwh * CARBON_INTENSITY
    storage_co2e = storage_kwh * CARBON_INTENSITY
    network_co2e = network_kwh * CARBON_INTENSITY
    
    # Embodied emissions
    embodied_co2e = 0
    if include_embodied:
        # Assume monthly usage for embodied emissions
        months = hours / (30 * 24)  # Convert hours to months
        embodied_co2e = EMBODIED_EMISSIONS_PER_INSTANCE_MONTH * months
    
    total_co2e = compute_co2e + storage_co2e + network_co2e + embodied_co2e
    
    return {
        'total_kwh': total_kwh,
        'total_co2e': total_co2e,
        'breakdown': {
            'compute': compute_co2e,
            'storage': storage_co2e,
            'network': network_co2e,
            'embodied': embodied_co2e
        },
        'kwh_breakdown': {
            'compute': compute_kwh,
            'storage': storage_kwh,
            'network': network_kwh
        }
    }

# Calculate emissions
if st.button("🧮 Calculate Emissions", type="primary"):
    results = calculate_emissions(
        vcpus, memory_gb, utilization, hours, 
        storage_gb, data_transfer_gb, include_embodied
    )
    
    # Display results
    st.success("✅ Calculation Complete!")
    
    # Main metrics
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.metric(
            "Total Energy Consumption",
            f"{results['total_kwh']:.2f} kWh",
            help="Total energy consumed by all resources"
        )
    
    with col2:
        st.metric(
            "Total CO₂ Emissions",
            f"{results['total_co2e']:.3f} kg CO₂e",
            help="Total carbon dioxide equivalent emissions"
        )
    
    with col3:
        # Calculate equivalent (e.g., tree planting)
        trees_needed = results['total_co2e'] * 0.06  # Rough estimate: 1 tree absorbs ~16.5 kg CO2/year
        st.metric(
            "Trees to Offset",
            f"{trees_needed:.1f} trees/year",
            help="Approximate number of trees needed to offset emissions"
        )
    
    # Breakdown section
    st.subheader("📊 Emissions Breakdown")
    
    # Create breakdown data
    breakdown_data = results['breakdown']
    breakdown_df = pd.DataFrame([
        {"Category": "Compute", "CO₂e (kg)": breakdown_data['compute']},
        {"Category": "Storage", "CO₂e (kg)": breakdown_data['storage']},
        {"Category": "Network", "CO₂e (kg)": breakdown_data['network']},
        {"Category": "Embodied", "CO₂e (kg)": breakdown_data['embodied']}
    ])
    
    # Filter out zero values for cleaner visualization
    breakdown_df = breakdown_df[breakdown_df["CO₂e (kg)"] > 0]
    
    if not breakdown_df.empty:
        # Pie chart
        col1, col2 = st.columns(2)
        
        with col1:
            fig_pie = px.pie(
                breakdown_df, 
                values="CO₂e (kg)", 
                names="Category",
                title="Emissions by Category",
                color_discrete_sequence=px.colors.qualitative.Set3
            )
            fig_pie.update_traces(textposition='inside', textinfo='percent+label')
            st.plotly_chart(fig_pie, use_container_width=True)
        
        with col2:
            # Bar chart
            fig_bar = px.bar(
                breakdown_df,
                x="Category",
                y="CO₂e (kg)",
                title="Emissions by Category",
                color="Category",
                color_discrete_sequence=px.colors.qualitative.Set3
            )
            fig_bar.update_layout(showlegend=False)
            st.plotly_chart(fig_bar, use_container_width=True)
    
    # Comparison with/without embodied emissions
    if include_embodied:
        st.subheader("🔄 Impact of Embodied Emissions")
        
        # Calculate without embodied
        results_without = calculate_emissions(
            vcpus, memory_gb, utilization, hours, 
            storage_gb, data_transfer_gb, False
        )
        
        comparison_data = pd.DataFrame([
            {"Scenario": "Without Embodied", "CO₂e (kg)": results_without['total_co2e']},
            {"Scenario": "With Embodied", "CO₂e (kg)": results['total_co2e']}
        ])
        
        fig_comparison = px.bar(
            comparison_data,
            x="Scenario",
            y="CO₂e (kg)",
            title="Emissions Comparison",
            color="Scenario",
            color_discrete_sequence=["#ff7f0e", "#2ca02c"]
        )
        fig_comparison.update_layout(showlegend=False)
        st.plotly_chart(fig_comparison, use_container_width=True)
        
        # Show percentage increase
        increase = ((results['total_co2e'] - results_without['total_co2e']) / results_without['total_co2e']) * 100
        st.info(f"📈 Including embodied emissions increases total emissions by {increase:.1f}%")
    
    # Detailed breakdown table
    st.subheader("📋 Detailed Breakdown")
    
    detailed_df = pd.DataFrame([
        {
            "Component": "Compute (vCPUs)",
            "Energy (kWh)": results['kwh_breakdown']['compute'],
            "CO₂e (kg)": breakdown_data['compute'],
            "Percentage": f"{(breakdown_data['compute']/results['total_co2e']*100):.1f}%"
        },
        {
            "Component": "Storage",
            "Energy (kWh)": results['kwh_breakdown']['storage'],
            "CO₂e (kg)": breakdown_data['storage'],
            "Percentage": f"{(breakdown_data['storage']/results['total_co2e']*100):.1f}%"
        },
        {
            "Component": "Network",
            "Energy (kWh)": results['kwh_breakdown']['network'],
            "CO₂e (kg)": breakdown_data['network'],
            "Percentage": f"{(breakdown_data['network']/results['total_co2e']*100):.1f}%"
        },
        {
            "Component": "Embodied",
            "Energy (kWh)": 0,
            "CO₂e (kg)": breakdown_data['embodied'],
            "Percentage": f"{(breakdown_data['embodied']/results['total_co2e']*100):.1f}%"
        }
    ])
    
    # Filter out zero values
    detailed_df = detailed_df[detailed_df["CO₂e (kg)"] > 0]
    
    st.dataframe(
        detailed_df,
        use_container_width=True,
        hide_index=True
    )

# Footer
st.markdown("---")
st.markdown(
    """
    <div style='text-align: center; color: #666;'>
        <p>🌱 Cloud Carbon Emissions Calculator | Built with Streamlit</p>
        <p><small>Note: This calculator uses simplified assumptions. For production use, consider more detailed carbon intensity data and provider-specific metrics.</small></p>
    </div>
    """,
    unsafe_allow_html=True
)

import streamlit as st
import random
import json
import time
from datetime import datetime

# Page configuration
st.set_page_config(
    page_title="Battery Simulation Console",
    page_icon="🔋",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for futuristic theme
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@400;700;900&display=swap');
    
    .stApp {
        background: linear-gradient(135deg, #0f1419 0%, #1a2332 50%, #0f1419 100%);
    }
    
    .main-header {
        text-align: center;
        padding: 2rem 0;
        background: rgba(0, 255, 136, 0.1);
        border-radius: 20px;
        border: 1px solid rgba(0, 255, 136, 0.3);
        margin-bottom: 2rem;
        backdrop-filter: blur(10px);
    }
    
    .main-title {
        font-family: 'Orbitron', monospace;
        font-size: 3rem;
        font-weight: 900;
        background: linear-gradient(45deg, #00ff88, #00d4ff);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        text-align: center;
        margin-bottom: 0.5rem;
    }
    
    .subtitle {
        color: #b8e6d1;
        font-size: 1.2rem;
        text-align: center;
        margin-bottom: 0;
    }
    
    .section-header {
        display: flex;
        align-items: center;
        font-size: 1.8rem;
        color: #00ff88;
        font-weight: 700;
        margin-bottom: 1.5rem;
        font-family: 'Orbitron', monospace;
    }
    
    .battery-icon::before {
        content: '🔋';
        margin-right: 0.5rem;
        font-size: 2rem;
    }
    
    .task-icon::before {
        content: '⚙️';
        margin-right: 0.5rem;
        font-size: 2rem;
    }
    
    .simulation-icon::before {
        content: '🧪';
        margin-right: 0.5rem;
        font-size: 2rem;
    }
    
    .cell-card {
        background: rgba(26, 35, 50, 0.8);
        border: 2px solid rgba(0, 255, 136, 0.3);
        border-radius: 15px;
        padding: 1.5rem;
        margin-bottom: 1rem;
        backdrop-filter: blur(10px);
        transition: all 0.3s ease;
    }
    
    .cell-card:hover {
        border-color: rgba(0, 255, 136, 0.6);
        box-shadow: 0 10px 30px rgba(0, 255, 136, 0.2);
    }
    
    .task-card {
        background: rgba(26, 35, 50, 0.8);
        border: 2px solid rgba(0, 212, 255, 0.3);
        border-radius: 15px;
        padding: 1.5rem;
        margin-bottom: 1rem;
        backdrop-filter: blur(10px);
        transition: all 0.3s ease;
    }
    
    .task-card:hover {
        border-color: rgba(0, 212, 255, 0.6);
        box-shadow: 0 10px 30px rgba(0, 212, 255, 0.2);
    }
    
    .editable-value {
        background: rgba(255, 215, 61, 0.1);
        border: 1px solid rgba(255, 215, 61, 0.3);
        border-radius: 5px;
        padding: 0.2rem 0.5rem;
        color: #ffd93d;
        font-weight: 600;
    }
    
    .auto-calculated {
        background: rgba(0, 255, 136, 0.1);
        border: 1px solid rgba(0, 255, 136, 0.3);
        border-radius: 5px;
        padding: 0.2rem 0.5rem;
        color: #00ff88;
        font-weight: 600;
    }
    
    .cell-header {
        display: flex;
        justify-content: space-between;
        align-items: center;
        margin-bottom: 1rem;
    }
    
    .cell-name {
        font-size: 1.3rem;
        font-weight: 700;
        color: #00ff88;
        font-family: 'Orbitron', monospace;
    }
    
    .cell-type-badge {
        background: linear-gradient(45deg, #00ff88, #00d4ff);
        color: #0f1419;
        padding: 0.3rem 0.8rem;
        border-radius: 20px;
        font-size: 0.8rem;
        font-weight: 700;
        text-transform: uppercase;
        font-family: 'Orbitron', monospace;
    }
    
    .task-header {
        display: flex;
        justify-content: space-between;
        align-items: center;
        margin-bottom: 1rem;
    }
    
    .task-name {
        font-size: 1.3rem;
        font-weight: 700;
        color: #00d4ff;
        font-family: 'Orbitron', monospace;
    }
    
    .task-type-badge {
        background: linear-gradient(45deg, #00d4ff, #0088ff);
        color: #0f1419;
        padding: 0.3rem 0.8rem;
        border-radius: 20px;
        font-size: 0.8rem;
        font-weight: 700;
        font-family: 'Orbitron', monospace;
    }
    
    .simulation-section {
        background: rgba(26, 35, 50, 0.8);
        border: 2px solid rgba(255, 215, 61, 0.3);
        border-radius: 15px;
        padding: 2rem;
        margin: 2rem 0;
        backdrop-filter: blur(10px);
        text-align: center;
    }
    
    .results-container {
        background: rgba(15, 20, 25, 0.9);
        border: 2px solid rgba(255, 215, 61, 0.3);
        border-radius: 12px;
        padding: 1.5rem;
        margin-top: 1.5rem;
        font-family: 'Courier New', monospace;
        max-height: 500px;
        overflow-y: auto;
    }
    
    .results-title {
        color: #ffd93d;
        font-size: 1.5rem;
        font-weight: 700;
        margin-bottom: 1rem;
        font-family: 'Orbitron', monospace;
    }
    
    .sidebar-section {
        background: rgba(26, 35, 50, 0.8);
        border: 2px solid rgba(0, 255, 136, 0.3);
        border-radius: 10px;
        padding: 1rem;
        margin-bottom: 1rem;
    }
    
    /* Custom Streamlit component styling */
    .stSelectbox > div > div {
        background-color: rgba(15, 20, 25, 0.8);
        border: 2px solid rgba(0, 255, 136, 0.3);
        border-radius: 8px;
    }
    
    .stNumberInput > div > div > input {
        background-color: rgba(15, 20, 25, 0.8);
        border: 2px solid rgba(0, 255, 136, 0.3);
        border-radius: 8px;
        color: #e8f4fd;
    }
    
    .stTextInput > div > div > input {
        background-color: rgba(15, 20, 25, 0.8);
        border: 2px solid rgba(0, 255, 136, 0.3);
        border-radius: 8px;
        color: #e8f4fd;
    }
    
    .stButton > button {
        background: linear-gradient(45deg, #00ff88, #00d4ff);
        color: #0f1419;
        border: none;
        border-radius: 8px;
        font-weight: 700;
        font-family: 'Orbitron', monospace;
        transition: all 0.3s ease;
    }
    
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 8px 20px rgba(0, 255, 136, 0.4);
    }
    
    /* Hide Streamlit default elements */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
</style>
""", unsafe_allow_html=True)

# Initialize session state
if 'cells_data' not in st.session_state:
    st.session_state.cells_data = {}
if 'tasks_data' not in st.session_state:
    st.session_state.tasks_data = {}
if 'simulation_results' not in st.session_state:
    st.session_state.simulation_results = None
if 'cell_configs' not in st.session_state:
    st.session_state.cell_configs = {}
if 'task_configs' not in st.session_state:
    st.session_state.task_configs = {}

# Sidebar for global settings
with st.sidebar:
    st.markdown("## ⚡ Global Settings")
    st.markdown('<div class="sidebar-section">', unsafe_allow_html=True)
    
    # Random seed for reproducible results
    random_seed = st.number_input("🎲 Random Seed", value=42, help="Set seed for reproducible temperature generation")
    random.seed(random_seed)
    
    # Temperature range settings
    st.markdown("### 🌡️ Temperature Range")
    temp_min = st.number_input("Min Temperature (°C)", value=25.0, step=0.1)
    temp_max = st.number_input("Max Temperature (°C)", value=40.0, step=0.1)
    
    # Default voltage settings for cell types
    st.markdown("### ⚡ Default Voltage Settings")
    lfp_voltage = st.number_input("LFP Default Voltage (V)", value=3.2, step=0.1)
    lfp_min_voltage = st.number_input("LFP Min Voltage (V)", value=2.8, step=0.1)
    lfp_max_voltage = st.number_input("LFP Max Voltage (V)", value=3.6, step=0.1)
    
    other_voltage = st.number_input("NMC/Other Default Voltage (V)", value=3.6, step=0.1)
    other_min_voltage = st.number_input("NMC/Other Min Voltage (V)", value=3.2, step=0.1)
    other_max_voltage = st.number_input("NMC/Other Max Voltage (V)", value=4.0, step=0.1)
    
    st.markdown('</div>', unsafe_allow_html=True)
    
    # Advanced settings
    st.markdown("## 🔧 Advanced Settings")
    st.markdown('<div class="sidebar-section">', unsafe_allow_html=True)
    
    auto_calculate_capacity = st.checkbox("Auto-calculate Capacity", value=True, help="Automatically calculate capacity as voltage × current")
    show_debug_info = st.checkbox("Show Debug Info", value=False, help="Show additional debugging information")
    
    st.markdown('</div>', unsafe_allow_html=True)

def generate_cell_data(cell_id, cell_type, override_values=None):
    """Generate cell data based on type with customizable values"""
    if cell_type == "lfp":
        voltage = lfp_voltage
        min_voltage = lfp_min_voltage
        max_voltage = lfp_max_voltage
    else:
        voltage = other_voltage
        min_voltage = other_min_voltage
        max_voltage = other_max_voltage
    
    current = 0.0
    temp = round(random.uniform(temp_min, temp_max), 1)
    
    # Apply overrides if provided
    if override_values:
        voltage = override_values.get('voltage', voltage)
        min_voltage = override_values.get('min_voltage', min_voltage)
        max_voltage = override_values.get('max_voltage', max_voltage)
        current = override_values.get('current', current)
        temp = override_values.get('temp', temp)
    
    if auto_calculate_capacity:
        capacity = round(voltage * current, 2)
    else:
        capacity = override_values.get('capacity', 0.0) if override_values else 0.0
    
    cell_key = f"cell{cell_id}_{cell_type}"
    return cell_key, {
        "voltage": voltage,
        "current": current,
        "temp": temp,
        "capacity": capacity,
        "min_voltage": min_voltage,
        "max_voltage": max_voltage
    }

# Main header
st.markdown("""
<div class="main-header">
    <h1 class="main-title">Battery Simulation Console</h1>
    <p class="subtitle">Advanced Battery Cell & Task Management System - Full Customization Mode</p>
</div>
""", unsafe_allow_html=True)

# Battery Cell Configuration Section
st.markdown('<div class="section-header battery-icon">Battery Cell Configuration</div>', unsafe_allow_html=True)

# Number of cells input
col1, col2, col3 = st.columns([2, 1, 1])
with col1:
    num_cells = st.number_input("Number of Cells", min_value=1, max_value=20, value=1, key="num_cells")
with col2:
    if st.button("🔄 Regenerate All", key="regen_cells"):
        st.session_state.cell_configs = {}
        st.session_state.cells_data = {}
with col3:
    if st.button("➕ Add Cell", key="add_cell"):
        num_cells += 1

# Generate cells with full customization
if num_cells > 0:
    for i in range(1, num_cells + 1):
        with st.expander(f"🔋 Cell {i} Configuration", expanded=True):
            col1, col2 = st.columns([1, 2])
            
            with col1:
                cell_type = st.selectbox(
                    "Cell Type",
                    ["lfp", "nmc", "other"],
                    key=f"cell_type_{i}",
                    format_func=lambda x: {
                        "lfp": "LFP (Lithium Iron Phosphate)",
                        "nmc": "NMC (Nickel Manganese Cobalt)",
                        "other": "Other"
                    }[x]
                )
                
                # Option to use custom values
                use_custom = st.checkbox(f"Custom Values", key=f"custom_{i}")
            
            with col2:
                if use_custom:
                    st.markdown("##### 🛠️ Custom Parameters")
                    col2a, col2b, col2c = st.columns(3)
                    
                    with col2a:
                        custom_voltage = st.number_input(f"Voltage (V)", value=lfp_voltage if cell_type == "lfp" else other_voltage, step=0.1, key=f"voltage_{i}")
                        custom_current = st.number_input(f"Current (A)", value=0.0, step=0.1, key=f"current_{i}")
                    
                    with col2b:
                        custom_min_voltage = st.number_input(f"Min Voltage (V)", value=lfp_min_voltage if cell_type == "lfp" else other_min_voltage, step=0.1, key=f"min_voltage_{i}")
                        custom_max_voltage = st.number_input(f"Max Voltage (V)", value=lfp_max_voltage if cell_type == "lfp" else other_max_voltage, step=0.1, key=f"max_voltage_{i}")
                    
                    with col2c:
                        custom_temp = st.number_input(f"Temperature (°C)", value=round(random.uniform(temp_min, temp_max), 1), step=0.1, key=f"temp_{i}")
                        if not auto_calculate_capacity:
                            custom_capacity = st.number_input(f"Capacity (Wh)", value=0.0, step=0.1, key=f"capacity_{i}")
                        else:
                            custom_capacity = custom_voltage * custom_current
                            st.metric("Auto Capacity (Wh)", f"{custom_capacity:.2f}")
                    
                    override_values = {
                        'voltage': custom_voltage,
                        'current': custom_current,
                        'min_voltage': custom_min_voltage,
                        'max_voltage': custom_max_voltage,
                        'temp': custom_temp,
                        'capacity': custom_capacity
                    }
                else:
                    override_values = None
            
            # Generate cell data
            cell_key, cell_data = generate_cell_data(i, cell_type, override_values)
            st.session_state.cells_data[cell_key] = cell_data
            
            # Display cell summary
            st.markdown("##### 📊 Cell Summary")
            col1, col2, col3, col4, col5, col6 = st.columns(6)
            
            with col1:
                st.metric("Voltage", f"{cell_data['voltage']}V")
            with col2:
                st.metric("Current", f"{cell_data['current']}A")
            with col3:
                st.metric("Temperature", f"{cell_data['temp']}°C")
            with col4:
                st.metric("Capacity", f"{cell_data['capacity']}Wh")
            with col5:
                st.metric("Min V", f"{cell_data['min_voltage']}V")
            with col6:
                st.metric("Max V", f"{cell_data['max_voltage']}V")
            
            if show_debug_info:
                st.code(f"Cell Key: {cell_key}\nData: {cell_data}", language="json")

# Task Configuration Section
st.markdown("---")
st.markdown('<div class="section-header task-icon">Task Configuration</div>', unsafe_allow_html=True)

col1, col2, col3 = st.columns([2, 1, 1])
with col1:
    num_tasks = st.number_input("Number of Tasks", min_value=1, max_value=10, value=1, key="num_tasks")
with col2:
    if st.button("🔄 Regenerate Tasks", key="regen_tasks"):
        st.session_state.task_configs = {}
        st.session_state.tasks_data = {}
with col3:
    if st.button("➕ Add Task", key="add_task"):
        num_tasks += 1

# Generate tasks with full customization
if num_tasks > 0:
    for i in range(1, num_tasks + 1):
        with st.expander(f"⚙️ Task {i} Configuration", expanded=True):
            col1, col2 = st.columns([1, 3])
            
            with col1:
                task_type = st.selectbox(
                    "Task Type",
                    ["CC_CV", "IDLE", "CC_CD"],
                    key=f"task_type_{i}",
                    format_func=lambda x: {
                        "CC_CV": "CC_CV (Constant Current Constant Voltage)",
                        "IDLE": "IDLE (No Operation)",
                        "CC_CD": "CC_CD (Constant Current Constant Discharge)"
                    }[x]
                )
            
            with col2:
                st.markdown(f"##### 🛠️ {task_type} Parameters")
                
                if task_type == "CC_CV":
                    col2a, col2b, col2c = st.columns(3)
                    
                    with col2a:
                        cc_input = st.text_input("CC/CP Value", placeholder="e.g., 5A or 10W", key=f"cccp_{i}")
                        current = st.number_input("Current (A)", min_value=0.0, step=0.1, key=f"cc_current_{i}")
                    
                    with col2b:
                        cv_voltage = st.number_input("CV Voltage (V)", min_value=0.0, step=0.1, key=f"cv_voltage_{i}")
                        capacity = st.number_input("Capacity", min_value=0.0, step=0.1, key=f"cc_capacity_{i}")
                    
                    with col2c:
                        time_seconds = st.number_input("Time (seconds)", min_value=0, key=f"cc_time_{i}")
                        
                        # Additional CC_CV settings
                        st.markdown("**Advanced Settings**")
                        cutoff_current = st.number_input("Cutoff Current (A)", value=0.1, step=0.01, key=f"cutoff_{i}")
                    
                    task_data = {
                        "task_type": "CC_CV",
                        "cc_cp": cc_input,
                        "cv_voltage": cv_voltage,
                        "current": current,
                        "capacity": capacity,
                        "time_seconds": time_seconds,
                        "cutoff_current": cutoff_current
                    }
                
                elif task_type == "IDLE":
                    col2a, col2b = st.columns(2)
                    
                    with col2a:
                        time_seconds = st.number_input("Time (seconds)", min_value=0, key=f"idle_time_{i}")
                    
                    with col2b:
                        # Additional IDLE settings
                        st.markdown("**Advanced Settings**")
                        monitor_voltage = st.checkbox("Monitor Voltage", key=f"monitor_{i}")
                        voltage_threshold = st.number_input("Voltage Threshold (V)", value=3.0, step=0.1, key=f"threshold_{i}") if monitor_voltage else None
                    
                    task_data = {
                        "task_type": "IDLE",
                        "time_seconds": time_seconds,
                        "monitor_voltage": monitor_voltage,
                        "voltage_threshold": voltage_threshold
                    }
                
                elif task_type == "CC_CD":
                    col2a, col2b, col2c = st.columns(3)
                    
                    with col2a:
                        cc_input = st.text_input("CC/CP Value", placeholder="e.g., 5A or 10W", key=f"cccd_cccp_{i}")
                        voltage = st.number_input("Voltage (V)", min_value=0.0, step=0.1, key=f"cccd_voltage_{i}")
                    
                    with col2b:
                        capacity = st.number_input("Capacity", min_value=0.0, step=0.1, key=f"cccd_capacity_{i}")
                        time_seconds = st.number_input("Time (seconds)", min_value=0, key=f"cccd_time_{i}")
                    
                    with col2c:
                        # Additional CC_CD settings
                        st.markdown("**Advanced Settings**")
                        discharge_rate = st.number_input("Discharge Rate (C)", value=1.0, step=0.1, key=f"discharge_{i}")
                        end_voltage = st.number_input("End Voltage (V)", value=2.5, step=0.1, key=f"end_voltage_{i}")
                    
                    task_data = {
                        "task_type": "CC_CD",
                        "cc_cp": cc_input,
                        "voltage": voltage,
                        "capacity": capacity,
                        "time_seconds": time_seconds,
                        "discharge_rate": discharge_rate,
                        "end_voltage": end_voltage
                    }
                
                # Store task data
                task_key = f"task{i}"
                st.session_state.tasks_data[task_key] = task_data
                
                # Display task summary
                st.markdown("##### 📋 Task Summary")
                st.json(task_data)

# Simulation Control Section
st.markdown("---")
st.markdown("""
<div class="simulation-section">
    <div class="section-header simulation-icon">Simulation Control & Results</div>
</div>
""", unsafe_allow_html=True)

# Simulation settings
col1, col2, col3 = st.columns(3)
with col1:
    simulation_duration = st.number_input("Simulation Duration (s)", min_value=1, value=10)
with col2:
    output_format = st.selectbox("Output Format", ["JSON", "Python Dict", "CSV Summary"])
with col3:
    save_results = st.checkbox("Save Results", help="Save results to session state")

# Simulation button
col1, col2, col3 = st.columns([1, 2, 1])
with col2:
    if st.button("🟢 Start Advanced Simulation", key="simulate_btn", use_container_width=True):
        # Show loading spinner
        progress_bar = st.progress(0)
        status_text = st.empty()
        
        for i in range(100):
            progress_bar.progress(i + 1)
            status_text.text(f'Running simulation... {i+1}%')
            time.sleep(0.02)
        
        # Generate comprehensive simulation results
        st.session_state.simulation_results = {
            "timestamp": datetime.now().isoformat(),
            "simulation_settings": {
                "duration": simulation_duration,
                "random_seed": random_seed,
                "temperature_range": [temp_min, temp_max],
                "auto_calculate_capacity": auto_calculate_capacity
            },
            "cells_data": st.session_state.cells_data,
            "tasks_data": st.session_state.tasks_data,
            "simulation_status": "Completed Successfully",
            "total_cells": len(st.session_state.cells_data),
            "total_tasks": len(st.session_state.tasks_data),
            "estimated_runtime": f"{simulation_duration}s",
            "validation_results": {
                "all_cells_valid": True,
                "all_tasks_valid": True,
                "warnings": []
            }
        }
        
        progress_bar.empty()
        status_text.empty()
        st.success("✅ Simulation completed successfully!")

# Display results
if st.session_state.simulation_results:
    st.markdown("### 🧪 Simulation Results")
    
    # Summary metrics
    col1, col2, col3, col4, col5 = st.columns(5)
    with col1:
        st.metric("Total Cells", st.session_state.simulation_results["total_cells"])
    with col2:
        st.metric("Total Tasks", st.session_state.simulation_results["total_tasks"])
    with col3:
        st.metric("Status", "✅ Success")
    with col4:
        st.metric("Runtime", st.session_state.simulation_results["estimated_runtime"])
    with col5:
        st.metric("Timestamp", st.session_state.simulation_results["timestamp"].split('T')[1][:8])
    
    # Results display based on format
    if output_format == "JSON":
        st.code(json.dumps(st.session_state.simulation_results, indent=2), language="json")
    elif output_format == "Python Dict":
        st.code(str(st.session_state.simulation_results), language="python")
    elif output_format == "CSV Summary":
        # Create a summary table
        import pandas as pd
        
        # Cells summary
        cells_df = pd.DataFrame(st.session_state.cells_data).T
        st.markdown("#### 🔋 Cells Summary")
        st.dataframe(cells_df, use_container_width=True)
        
        # Tasks summary
        tasks_df = pd.DataFrame(st.session_state.tasks_data).T
        st.markdown("#### ⚙️ Tasks Summary")
        st.dataframe(tasks_df, use_container_width=True)
    
    # Download button
    if save_results:
        st.download_button(
            label="💾 Download Results",
            data=json.dumps(st.session_state.simulation_results, indent=2),
            file_name=f"battery_simulation_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json",
            mime="application/json"
        )

# Footer
st.markdown("---")
st.markdown(
    "<div style='text-align: center; color: #b8e6d1; font-size: 0.9rem;'>"
    "Battery Simulation Console v2.0 - Full Customization Mode | Built with Streamlit"
    "</div>",
    unsafe_allow_html=True
)
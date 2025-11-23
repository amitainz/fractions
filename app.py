import streamlit as st
import matplotlib.pyplot as plt
import numpy as np
from fractions import Fraction

st.set_page_config(page_title="Fraction Number Line", layout="wide")

st.title("Fraction Number Line Visualizer")

# Sidebar inputs
st.sidebar.header("Settings")

# Interval fraction
st.sidebar.subheader("Tick Interval")
col1, col2 = st.sidebar.columns(2)
with col1:
    interval_num = st.number_input("Numerator", value=1, min_value=1, step=1, key="interval_num")
with col2:
    interval_den = st.number_input("Denominator", value=4, min_value=1, step=1, key="interval_den")

# First fraction
st.sidebar.subheader("First Fraction")
col3, col4 = st.sidebar.columns(2)
with col3:
    frac1_num = st.number_input("Numerator", value=1, step=1, key="frac1_num")
with col4:
    frac1_den = st.number_input("Denominator", value=4, min_value=1, step=1, key="frac1_den")

# Second fraction
st.sidebar.subheader("Second Fraction")
col5, col6 = st.sidebar.columns(2)
with col5:
    frac2_num = st.number_input("Numerator", value=2, step=1, key="frac2_num")
with col6:
    frac2_den = st.number_input("Denominator", value=3, min_value=1, step=1, key="frac2_den")

# Checkboxes for what to display
st.sidebar.subheader("Display Options")
st.sidebar.markdown("**Show** | **Value**")

col_a1, col_a2 = st.sidebar.columns([2, 1])
with col_a1:
    show_a = st.checkbox("Show a", value=True)
with col_a2:
    show_a_value = st.checkbox("", value=True, key="show_a_value")

col_b1, col_b2 = st.sidebar.columns([2, 1])
with col_b1:
    show_b = st.checkbox("Show b", value=True)
with col_b2:
    show_b_value = st.checkbox("", value=True, key="show_b_value")

col_add1, col_add2 = st.sidebar.columns([2, 1])
with col_add1:
    show_add = st.checkbox("Show a+b", value=True)
with col_add2:
    show_add_value = st.checkbox("", value=False, key="show_add_value")

# Calculate fractions
interval = Fraction(interval_num, interval_den)
frac1 = Fraction(frac1_num, frac1_den)
frac2 = Fraction(frac2_num, frac2_den)

# Build data for bars based on checkboxes
bars_above = []  # a and b juxtaposed
bar_below = None  # a+b
color_map = {'a': 'red', 'b': 'blue', 'a+b': 'green'}

if show_a:
    label = "a"
    if show_a_value:
        label += f" = {frac1}"
    bars_above.append({
        'start': 0,
        'end': float(frac1),
        'label': label,
        'color': color_map['a']
    })

if show_b:
    label = "b"
    if show_b_value:
        label += f" = {frac2}"
    # b starts where a ends (juxtaposed)
    start_pos = float(frac1) if show_a else 0
    bars_above.append({
        'start': start_pos,
        'end': start_pos + float(frac2),
        'label': label,
        'color': color_map['b']
    })

if show_add:
    result_add = frac1 + frac2
    label = "a+b"
    if show_add_value:
        label += f" = {result_add}"
    bar_below = {
        'start': 0,
        'end': float(result_add),
        'label': label,
        'color': color_map['a+b']
    }

title = f"Number Line (a = {frac1}, b = {frac2})"

# Determine range for number line
all_values = [0]
for bar in bars_above:
    all_values.extend([bar['start'], bar['end']])
if bar_below:
    all_values.extend([bar_below['start'], bar_below['end']])
min_pos = min(all_values)
max_pos = max(all_values)
margin = max(1, (max_pos - min_pos) * 0.2)
line_start = min_pos - margin
line_end = max_pos + margin

# Round to nearest interval
line_start = float(interval) * np.floor(line_start / float(interval))
line_end = float(interval) * np.ceil(line_end / float(interval))

# Generate tick positions
tick_positions = np.arange(line_start, line_end + float(interval)/2, float(interval))

# Create the plot
fig, ax = plt.subplots(figsize=(14, 6))

# Draw the main line
ax.plot([line_start, line_end], [0, 0], 'k-', linewidth=2)

# Draw tick marks
for tick in tick_positions:
    ax.plot([tick, tick], [-0.1, 0.1], 'k-', linewidth=1)
    # Label the tick only at whole integers
    if abs(tick - round(tick)) < 1e-9:  # Check if it's a whole number
        ax.text(tick, -0.6, str(int(round(tick))), ha='center', va='top', fontsize=10)

# Draw horizontal bars
bar_height = 0.3

# Draw bars above the axis (a and b juxtaposed)
for bar in bars_above:
    start = bar['start']
    end = bar['end']
    width = end - start
    color = bar['color']
    label = bar['label']
    
    # Draw the bar directly above the axis (bottom edge at y=0)
    rect = plt.Rectangle((start, 0), width, bar_height,
                         facecolor=color, edgecolor='black', linewidth=2, alpha=0.7)
    ax.add_patch(rect)
    
    # Add label above the bar
    mid_point = (start + end) / 2
    ax.text(mid_point, bar_height + 0.05, label, ha='center', va='bottom', 
            fontsize=12, color=color, fontweight='bold')

# Draw bar below the axis (a+b)
if bar_below:
    start = bar_below['start']
    end = bar_below['end']
    width = end - start
    color = bar_below['color']
    label = bar_below['label']
    
    # Draw the bar directly below the axis (top edge at y=0)
    rect = plt.Rectangle((start, -bar_height), width, bar_height,
                         facecolor=color, edgecolor='black', linewidth=2, alpha=0.7)
    ax.add_patch(rect)
    
    # Add label below the bar
    mid_point = (start + end) / 2
    ax.text(mid_point, -bar_height - 0.05, label, ha='center', va='top', 
            fontsize=12, color=color, fontweight='bold')

ax.set_ylim(-0.8, 0.8)
ax.set_xlim(line_start - float(interval), line_end + float(interval))
ax.axis('off')
ax.set_title(title, fontsize=16, pad=20)

st.pyplot(fig)

# Display information
st.sidebar.markdown("---")
st.sidebar.subheader("Information")
st.sidebar.write(f"Interval: {interval} = {float(interval):.4f}")
st.sidebar.write(f"a = {frac1} = {float(frac1):.4f}")
st.sidebar.write(f"b = {frac2} = {float(frac2):.4f}")
if show_add:
    result_add = frac1 + frac2
    st.sidebar.write(f"a+b = {result_add} = {float(result_add):.4f}")


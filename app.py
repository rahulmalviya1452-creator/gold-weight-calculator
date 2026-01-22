import streamlit as st

# Page configuration for a professional look
st.set_page_config(page_title="Jewelry Weight Calculator", page_icon="💎")

st.title("💎 Jewelry Dashboard")
st.markdown("Calculate Net Gold weight by deducting stone weight automatically.")

# Layout with columns for a dashboard feel
col1, col2 = st.columns(2)

with col1:
    st.header("Input Details")
    gross_weight = st.number_input("Gross Gold Weight (grams)", min_value=0.0, step=0.01, format="%.3f")
    stone_weight = st.number_input("Diamond / Moissanite Weight (carats)", min_value=0.0, step=0.01, format="%.3f")

# Calculation Logic
# 1 Carat = 0.20 Grams
stone_weight_in_grams = stone_weight * 0.20
net_weight = gross_weight - stone_weight_in_grams

with col2:
    st.header("Calculated Results")
    
    # Displaying results in "Metric Cards"
    st.metric(label="Net Gold Weight (grams)", value=f"{net_weight:.3f} g")
    
    with st.expander("View Calculation Breakdown"):
        st.write(f"**Gross Weight:** {gross_weight} g")
        st.write(f"**Stone Weight Conversion:** {stone_weight} cts × 0.20 = {stone_weight_in_grams:.3f} g")
        st.write(f"**Final Formula:** {gross_weight} - {stone_weight_in_grams:.3f} = {net_weight:.3f} g")

# Footer
st.divider()
st.caption("User-friendly Dashboard | Built with Streamlit")
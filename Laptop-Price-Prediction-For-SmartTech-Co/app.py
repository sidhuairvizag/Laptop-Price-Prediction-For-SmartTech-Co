import streamlit as st
import pandas as pd
import pickle

# Page Configuration
st.set_page_config(
    page_title="Laptop Price Predictor",
    page_icon="🖥️",
    layout="centered"
)

# Title
st.markdown("<h2 style='text-align: center; color: #1E88E5;'>🖥️ Laptop Price Predictor</h2>", unsafe_allow_html=True)

# Load Model
with st.spinner("Loading Model..."):
    try:
        with open('pipe.pkl', 'rb') as file:
            model_pipeline = pickle.load(file)
        st.success("✅ Model Loaded Successfully!")
    except FileNotFoundError:
        st.error("❌ pipe.pkl file not found! Please put it in the same folder as app.py")
        st.stop()
    except Exception as e:
        st.error(f"Error loading model: {e}")
        st.stop()

st.markdown("### Enter Laptop Specifications")

# Two Column Layout
col1, col2 = st.columns(2)

with col1:
    company = st.selectbox("Company", 
        ['Apple','Dell','HP','Lenovo','Asus','Acer','MSI','Microsoft','Razer'])
    
    typename = st.selectbox("Type", 
        ['Ultrabook','Notebook','Gaming','2 in 1 Convertible'])
    
    ram = st.slider("RAM (GB)", 4, 64, 8, 4)
    weight = st.slider("Weight (kg)", 0.5, 5.0, 1.37, 0.1)
    
    touch = st.selectbox("Touchscreen", [0, 1], format_func=lambda x: "Yes" if x == 1 else "No")
    ips = st.selectbox("IPS Panel", [0, 1], format_func=lambda x: "Yes" if x == 1 else "No")

with col2:
    ppi = st.number_input("PPI", value=226.98, min_value=50.0, max_value=500.0, step=0.01)
    
    cpu = st.selectbox("CPU", 
        ['Intel Core i5','Intel Core i7','Intel Core i3','Other Intel Processor','AMD Processor'])
    
    hdd = st.slider("HDD (GB)", 0, 2000, 0, 128)
    ssd = st.slider("SSD (GB)", 0, 2000, 128, 128)
    
    gpu = st.selectbox("GPU", ['Intel','Nvidia','AMD'])
    os = st.selectbox("OS", ['Mac','Windows','Others/No OS/Linux'])

# Prediction Button
if st.button("🔮 Predict Price", type="primary", use_container_width=True):
    with st.spinner("Predicting..."):
        input_data = {
            'Company': company,
            'TypeName': typename,
            'Ram': ram,
            'Weight': weight,
            'Touchscreen': touch,
            'Ips': ips,
            'ppi': ppi,
            'Cpu_brand': cpu,
            'HDD': hdd,
            'SSD': ssd,
            'Gpu_brand': gpu,
            'os': os
        }
        
        df = pd.DataFrame([input_data])
        
        try:
            price = model_pipeline.predict(df)[0]
            st.success(f"🎉 **Predicted Price: ₹{price:,.2f}**")
            st.balloons()
        except Exception as e:
            st.error(f"Prediction Error: {e}")

st.caption("Note: pipe.pkl is compulsory")
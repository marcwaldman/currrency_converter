import streamlit as st
import requests

# Page Configuration
st.set_page_config(page_title="Currency Converter", page_icon="💰")

# Constants
API_BASE = "https://api.frankfurter.dev/v1"

# Utility function to fetch currencies
@st.cache_data(ttl=3600)  # Cache for 1 hour to improve performance
def get_currencies():
    try:
        response = requests.get(f"{API_BASE}/currencies")
        response.raise_for_status()
        return response.json()
    except Exception as e:
        st.error(f"Error loading currencies: {e}")
        return {"USD": "US Dollar", "EUR": "Euro"}

# Initialize State for Swapping
if 'from_currency' not in st.session_state:
    st.session_state.from_currency = "USD"
if 'to_currency' not in st.session_state:
    st.session_state.to_currency = "EUR"

def swap_currencies():
    old_from = st.session_state.from_currency
    st.session_state.from_currency = st.session_state.to_currency
    st.session_state.to_currency = old_from

# UI Layout
st.title("💰 Currency Converter")
st.caption("Real-time rates via Frankfurter API")

# Fetch data
currencies = get_currencies()
currency_list = list(currencies.keys())
currency_options = [f"{code} - {currencies[code]}" for code in currency_list]

# Main Form
with st.container():
    amount = st.number_input("Amount", min_value=0.01, value=10.0, step=1.0)
    
    col1, col_mid, col2 = st.columns([1, 0.2, 1])
    
    with col1:
        from_code = st.selectbox(
            "From", 
            options=currency_list,
            format_func=lambda x: f"{x} - {currencies[x]}",
            key="from_currency"
        )
        
    with col_mid:
        st.write("##") # Spacer
        st.button("⇄", on_click=swap_currencies, help="Swap currencies")
        
    with col2:
        to_code = st.selectbox(
            "To", 
            options=currency_list,
            format_func=lambda x: f"{x} - {currencies[x]}",
            key="to_currency"
        )

    if st.button("Convert Now", type="primary", use_container_width=True):
        if from_code == to_code:
            st.success(f"{amount:.2f} {from_code} = {amount:.2f} {to_code}")
            st.info(f"Exchange Rate: 1 {from_code} = 1.0000 {to_code}")
        else:
            with st.spinner("Fetching latest rates..."):
                try:
                    url = f"{API_BASE}/latest?amount={amount}&from={from_code}&to={to_code}"
                    res = requests.get(url)
                    res.raise_for_status()
                    data = res.json()
                    
                    converted_val = data['rates'][to_code]
                    rate = converted_val / amount
                    
                    st.balloons()
                    st.success(f"### {amount:,.2f} {from_code} = {converted_val:,.2f} {to_code}")
                    st.info(f"Exchange Rate: 1 {from_code} = {rate:.4f} {to_code}")
                    
                except Exception as e:
                    st.error(f"Couldn't complete conversion: {e}")

# Footer
st.divider()
st.markdown(f"**Data Source:** [Frankfurter API](https://frankfurter.dev/)")
# run with streamlit run streamlit_version.py
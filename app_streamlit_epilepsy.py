import streamlit as st
import json
import os

# --- Configuration and Data Loading ---
st.set_page_config(
    page_title="Basket Checker - Epilepsy MB",
    layout="centered",
    initial_sidebar_state="expanded"
)

# Use a context manager to handle file paths robustly
def load_json(filename):
    """Loads a JSON file from the current directory."""
    try:
        with open(os.path.join(os.path.dirname(__file__), filename), 'r') as f:
            return json.load(f)
    except FileNotFoundError:
        st.error(f"Error: The file '{filename}' was not found.")
        st.stop()
    except json.JSONDecodeError:
        st.error(f"Error: The file '{filename}' contains invalid JSON.")
        st.stop()

VALID_ICD10_DATA = load_json("valid_icd10_epilepsy.json")
EPILEPSY_MB_DATA = load_json("epilepsy_mb.json")

# --- UI Components and State Management ---
st.title("Basket Checker — Epilepsy MB")
st.markdown("""
<style>
.st-emotion-cache-1wv34i0 {
    font-size: 1.25rem;
    font-weight: 600;
    color: #4CAF50;
}
.st-emotion-cache-1wv34i0 p {
    font-size: 1.25rem;
    font-weight: 600;
    color: #4CAF50;
}
</style>
""", unsafe_allow_html=True)

st.write("This application validates a medicine basket based on specific ICD-10 codes and medicine data.")

# Initialize session state for the form visibility
if 'show_create_form' not in st.session_state:
    st.session_state.show_create_form = False

# --- Core Validation Logic ---
def validate_input(icd_code, med_code, quantity, is_loaded):
    """
    Validates the basket based on the provided logic.
    Returns a tuple of (status, message).
    """
    # Check for an exact match for the ICD-10 code
    valid_icd_found = icd_code in VALID_ICD10_DATA["valid_icd10"]
    
    med_in_basket = any(med_code.upper() == med["code"].upper() for med in EPILEPSY_MB_DATA["medicines"])
    
    max_qty_allowed = EPILEPSY_MB_DATA["max_quantity_per_request"]
    quantity_ok = quantity <= max_qty_allowed

    if valid_icd_found and med_in_basket and quantity_ok:
        if not is_loaded:
            return "trigger_creation", "Basket creation triggered. Please create the basket below."
        else:
            return "proceed_to_authorization", "Basket loaded. Proceeding to authorization."
    else:
        reasons = []
        if not valid_icd_found:
            reasons.append("Invalid ICD-10 code.")
        if not med_in_basket:
            reasons.append("Requested medicine not in basket.")
        if not quantity_ok:
            reasons.append("Requested quantity exceeds maximum allowed.")
        return "manual_intervention", f"Manual intervention required: {', '.join(reasons)}"

# --- Main Form ---
st.markdown("---")
with st.container(border=True):
    st.markdown("### 💊 Basket Validation")
    with st.form(key="main_form"):
        col1, col2, col3 = st.columns([1, 1, 1])
        with col1:
            icd_input = st.text_input("Submitted ICD-10 code")
        with col2:
            med_input = st.text_input("Requested medicine code")
        with col3:
            qty_input = st.number_input("Requested quantity", min_value=1, value=1)
        
        # Use a dynamic toggle button for the 'is basket loaded' option
        is_basket_loaded = st.toggle("Is the 'Epilepsy MB' basket already loaded?", help="Use this to check if a basket is already in progress.")
        
        submit_button = st.form_submit_button("Check Basket", use_container_width=True)

        if submit_button:
            status, message = validate_input(icd_input.upper(), med_input.upper(), qty_input, is_basket_loaded)
            
            if status == "trigger_creation":
                st.success(f"Action: {status.upper()} - {message}")
                st.session_state.show_create_form = True
            elif status == "proceed_to_authorization":
                st.success(f"Action: {status.upper()} - {message}")
                st.session_state.show_create_form = False
            else:
                st.error(f"Action: {status.upper()} - {message}")
                st.session_state.show_create_form = False

# --- Conditional Basket Creation Form ---
if st.session_state.show_create_form:
    st.markdown("---")
    # Use a collapsible expander for the basket creation form
    with st.expander("✨ Manual Basket Creation", expanded=True):
        with st.container(border=True):
            with st.form(key="creation_form"):
                new_med_name = st.text_input("Medicine Name", placeholder="Keppra")
                new_med_code = st.text_input("Medicine Code", placeholder="KEP_1")
                new_max_qty = st.number_input("Maximum Quantity", min_value=1, value=1)
                
                create_button = st.form_submit_button("Create Basket", use_container_width=True)

            if create_button:
                new_basket_data = {
                    "name": EPILEPSY_MB_DATA["name"],
                    "max_quantity_per_request": new_max_qty,
                    "medicines": [
                        {
                            "name": new_med_name,
                            "code": new_med_code
                        }
                    ]
                }
                st.json(new_basket_data)
                st.info("Basket created for demonstration. Data is not saved.")
                st.session_state.show_create_form = False

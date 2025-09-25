Epilepsy MB Basket Checker (Flexible Inputs and Form Generation)
This application implements the Epilepsy MB basket rules and features a dynamic form for manual basket creation.

The logic requires an exact match for all ICD-10 codes from the valid_icd10_epilepsy.json file.

Files:

valid_icd10_epilepsy.json: Valid ICD-10 codes for Epilepsy.
epilepsy_mb.json: Basket medicines and max quantity.
app_streamlit_epilepsy.py: The Streamlit application.
README.txt: This documentation file.

To Run Locally:

1. Ensure you have Python and pip installed.
2. Open your terminal or command prompt.
3. Navigate to the directory containing these files.
4. Install Streamlit: pip install streamlit
5. Run the app: streamlit run app_streamlit_epilepsy.py



To Deploy to Streamlit Cloud:

1. Upload these four files to a public GitHub repository.
2. Go to share.streamlit.io and create a new app.
3. Set the main file path to app_streamlit_epilepsy.py.
4. Deploy, and you will receive a public URL for your application.

import requests
import streamlit as st
import pandas as pd

url2 = 'http://127.0.0.1:8000/appointments_by'
#url2 = 'http://127.0.0.1:8000/get_all_appointments_local'

def get_appointments(date:str):
    response = requests.get(url2, params={'value' : date})
    if response.status_code == 200:
        return response.json()  
    else:
        return None

def execute_get(date:str):
    res = get_appointments(date)
    df = pd.DataFrame(res)
    st.dataframe(df, use_container_width=True)

with st.form("Form de busqueda", clear_on_submit=False)    :
    st.write('# Busque citas aqui')
    fecha = st.date_input("Fecha")
    buscar_button = st.form_submit_button('Buscar')
    
if buscar_button:
    if not fecha:
        st.error("Fecha es requerido")
    else:
        execute_get(fecha.strftime("%Y-%m-%d"))
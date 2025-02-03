import requests
import streamlit as st
import datetime

url1 = 'http://127.0.0.1:8000/new_appointment_local'

def post_appointment(data):
    response = requests.post(url1, json=data)
    if response.status_code == 200:
        return response.json()  
    else:
        return None

def execute_post(cedula, nombres, apellidos, edad, fecha, hora):
    
    json_object = {
        "cedula" : cedula,
        "nombres" : nombres,
        "apellidos" : apellidos,
        "edad" : edad,
        "fecha" : fecha.strftime("%Y-%m-%d"),
        "hora" : hora.strftime("%H-%m")
    }
    
    res = post_appointment(json_object)
    st.write(res)
    

st.write('# Agende sus citas aqui')

with st.form("Form de citas", clear_on_submit=True):
    cedula = st.text_input('Cedula')
    nombres = st.text_input('Nombres')
    apellidos = st.text_input('Apellidos')
    edad = st.text_input('Edad')
    hora = st.time_input("Hora", value="now")
    fecha = st.date_input("Fecha")
    st.form_submit_button('Agendar',on_click= lambda: execute_post(cedula, nombres, apellidos, edad, fecha, hora))



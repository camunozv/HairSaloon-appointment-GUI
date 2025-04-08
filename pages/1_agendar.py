import requests
import streamlit as st
from datetime import date, time, timedelta

#url1 = 'http://127.0.0.1:8000/new_appointment_local'
url1 = 'http://127.0.0.1:8000/new_appointments'

# Hora de inicio y fin de agendamientos
min_time = time(8, 0)
max_time = time(16, 0)  

# Fecha mínima de agendamiento el día de mañana.
minimum_date = date.today() + timedelta(days = 1)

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
        "hora" : hora.strftime("%H:%m")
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
    fecha = st.date_input("Fecha", min_value=minimum_date)
    submit_button = st.form_submit_button('Agendar')

if submit_button:
    if not cedula:
        st.error("Cédula es requerido")
    elif not nombres:
        st.error("Nombres es requerido")
    elif not apellidos:
        st.error("Apellidos es requerido")
    elif not edad:
        st.error("Edad es requerido")
    elif hora < min_time or hora > max_time:
        st.error("Horario de atención entre 8 am y 4 pm")
    else:
        execute_post(cedula, nombres, apellidos, edad, fecha, hora)
        st.success("Formulario subido exitosamente")
        


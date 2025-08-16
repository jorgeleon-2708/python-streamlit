import streamlit as st

st.title("Operaciones Matemáticas Básicas")

# Entrada de números
num1 = st.number_input("Ingrese el primer número", value=0.0)
num2 = st.number_input("Ingrese el segundo número", value=0.0)

# Botón para calcular
if st.button("Calcular"):
    suma = num1 + num2
    resta = num1 - num2
    multiplicacion = num1 * num2
    # Manejo de división por cero
    if num2 != 0:
        division = num1 / num2
    else:
        division = "Error: división por cero"

    st.write(f"Suma: {suma}")
    st.write(f"Resta: {resta}")
    st.write(f"Multiplicación: {multiplicacion}")
    st.write(f"División: {division}")

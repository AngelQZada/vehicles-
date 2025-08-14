import streamlit as st
import pandas as pd
import plotly.graph_objects as go


# Se leen los datos del archivo CSV
df = pd.read_csv('vehicles.csv')

# Se crea un encabezado en la aplicación Streamlit
st.header('Vehiculos en venta en USA')

# Se crea un botón en streamlit
hist_button = st.button('Construir Histograma')

# Lógica a ajecutarse al dar clic en el botón
if hist_button:
    # se crea un mensaje en la apliacion
    st.write('Construyendo Histograma...')

    #Crear un histograma utilizando plotly.graph_objects
    # Se crea una figura vacía y luego se añade un rastro de histograma
    fig = go.Figure(data=[go.Histogram(x=df['odometer'])])

    #Titulo del gráfico
    fig.update_layout(title_text='Distribución del Odómetro')

    # Mostrar el gráfico Plotly en la aplicación Streamlit
    st.plotly_chart(fig, use_container_width=True)

# Se crea otro botón en streamlit
scatter_button = st.button('Construir grafico de dispersión')

# Lógica a ajecutarse al dar clic en el botón
if scatter_button:
    # Se crea un mensaje en la apliacion
    st.write('Construyendo gráfico de dispersión...')

    # Crear un gráfico de dispersión utilizando plotly.graph_objects
    # Se crea una figura vacía y luego se añade un rastro de scatter
    fig2 = go.Figure(data=[go.Scatter(x=df['odometer'], y=df['price'], mode='markers')])

    # Titulo del gráfico
    fig2.update_layout(title_text='Relación entre Odómetro y Precio')

    # Mostrar el gráfico Plotly en la aplicación Streamlit
    st.plotly_chart(fig2, use_container_width=True)

import streamlit as st
from pathlib import Path



st.set_page_config(
    page_title='Calculadora',
    page_icon='🧮',
    layout='centered'
)



'''
# 🧮 Minha Calculadora

Realize operações matemáticas de forma simples e rápida.
'''



IMAGEM = Path(__file__).parent / 'gatito.jpg'

if IMAGEM.exists():
    st.image(str(IMAGEM), use_container_width=True)
else:
    st.warning("Imagem gatito.jpg não encontrada.")


st.header('Informe os números', divider='gray')

col1, col2 = st.columns(2)

with col1:
    numero1 = st.number_input(
        'Primeiro número:',
        value=0.0
    )

with col2:
    numero2 = st.number_input(
        'Segundo número:',
        value=0.0
    )


st.header('Escolha a operação', divider='gray')

operacao = st.selectbox(
    'Qual operação deseja realizar?',
    ['Adição (+)', 'Subtração (-)', 'Multiplicação (*)', 'Divisão (/)']
)


st.header('Resultado', divider='gray')

if st.button('Calcular'):

    if operacao == 'Adição (+)':
        resultado = numero1 + numero2
        st.success(f'Resultado: {resultado}')

    elif operacao == 'Subtração (-)':
        resultado = numero1 - numero2
        st.success(f'Resultado: {resultado}')

    elif operacao == 'Multiplicação (*)':
        resultado = numero1 * numero2
        st.success(f'Resultado: {resultado}')

    elif operacao == 'Divisão (/)':

        # Verifica se o segundo número é zero antes de dividir
        if numero2 == 0:
            st.error('Não é possível realizar divisão por zero!')
        else:
            resultado = numero1 / numero2
            st.success(f'Resultado: {resultado}')

st.divider()

st.caption('Calculadora desenvolvida utilizando Python e Streamlit.')

import streamlit as st

PESOS = [3, 3, 4]
SOMA_PESOS = sum(PESOS)
MEDIA_MINIMA = 6.0
TARGET_SUM = MEDIA_MINIMA * SOMA_PESOS  # 60

def calcular_media(notas):
    soma_ponderada = sum(n * p for n, p in zip(notas, PESOS))
    media = soma_ponderada / SOMA_PESOS
    return round(media, 2), round(soma_ponderada, 2)

def calcular_necessario(notas, soma_ponderada):
    necessario_por_trimestre = []
    for i in range(3):
        peso_i = PESOS[i]
        soma_outras = soma_ponderada - notas[i] * peso_i
        necessario = (TARGET_SUM - soma_outras) / peso_i
        necessario = round(necessario, 2)
        necessario_por_trimestre.append(necessario)
    return necessario_por_trimestre

st.title("Sistema de Cálculo de Notas Escolar")
st.markdown("""
Este app calcula a média ponderada das 3 notas trimestrais com pesos 3, 3 e 4.
Informe as notas (0 a 10), depois veja o resultado: aprovado ou reprovado.
""")

# Inputs das notas
n1 = st.number_input("Nota do 1º trimestre", min_value=0.0, max_value=10.0, step=0.01, format="%.2f")
n2 = st.number_input("Nota do 2º trimestre", min_value=0.0, max_value=10.0, step=0.01, format="%.2f")
n3 = st.number_input("Nota do 3º trimestre", min_value=0.0, max_value=10.0, step=0.01, format="%.2f")

notas = [n1, n2, n3]
media, soma_ponderada = calcular_media(notas)

st.write("---")
st.write(f"**Média final:** {media:.2f}")

if media >= MEDIA_MINIMA:
    st.success("✅ Aprovado! Parabéns.")
else:
    falta = MEDIA_MINIMA - media
    st.error(f"❌ Reprovado. Faltam {falta:.2f} ponto(s) para passar.")
    necessarios = calcular_necessario(notas, soma_ponderada)
    st.write("### Notas necessárias para alcançar média 6.0 considerando manter as outras:")
    for i, n in enumerate(necessarios, start=1):
        if n <= 0:
            msg = "já suficiente (não precisa aumentar)"
        elif n <= 10:
            aumento = max(0.0, n - notas[i-1])
            msg = f"precisa {n:.2f} no {i}º trimestre (aumentar {aumento:.2f})"
        else:
            msg = f"impossível só ajustando este trimestre (precisaria {n:.2f} > 10)"
        st.write(f"- {i}º trimestre: {msg}")

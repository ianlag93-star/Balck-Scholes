# Calculadora Interactiva: Ecuación de Black-Scholes

Esta aplicación en Streamlit implementa el modelo de Black-Scholes para la fijación de precios de opciones financieras europeas (Call/Put), incluyendo el cálculo analítico y la visualización vectorizada de las Griegas (Delta y Gamma).

## Requisitos Previos
Se recomienda utilizar `uv` para una instalación rápida, aunque `pip` estándar también funciona.

## Instalación y Ejecución

1. **Clonar el repositorio:**
   ```bash
   git clone [https://github.com/tu-usuario/calculadora-opciones.git](https://github.com/tu-usuario/calculadora-opciones.git)
   cd calculadora-opciones

2. Crear y activar el entorno virtual:
    uv venv
    source .venv/bin/activate  En Linux/macOS
    .venv\Scripts\activate     En Windows

3. Instalar dependencias:
    uv pip install -r requirements.txt

4. Levantar el srvidor local:
    streamlit run calculadora_bs.py
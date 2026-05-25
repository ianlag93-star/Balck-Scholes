import streamlit as st
import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import norm
from dataclasses import dataclass
from typing import TypeVar, Generic

T_Num = TypeVar('T_Num', float, np.ndarray)

@dataclass
class MotorBlackScholes(Generic[T_Num]):
    
    S: T_Num
    K: float
    T: float
    r: float
    sigma: float
    tipo: str = 'call'

    @property
    def d1(self) -> T_Num:
        tiempo_seguro = np.maximum(self.T, 1e-10) 
        return (np.log(self.S / self.K) + (self.r + 0.5 * self.sigma**2) * tiempo_seguro) / (self.sigma * np.sqrt(tiempo_seguro))

    @property
    def d2(self) -> T_Num:
        tiempo_seguro = np.maximum(self.T, 1e-10)
        return self.d1 - self.sigma * np.sqrt(tiempo_seguro)

    def precio(self) -> T_Num:
        if self.tipo == 'call':
            return self.S * norm.cdf(self.d1) - self.K * np.exp(-self.r * self.T) * norm.cdf(self.d2)
        else:
            return self.K * np.exp(-self.r * self.T) * norm.cdf(-self.d2) - self.S * norm.cdf(-self.d1)

    def delta(self) -> T_Num:
        
        if self.tipo == 'call':
            return norm.cdf(self.d1) # type: ignore
        
        else:
            return norm.cdf(self.d1) - 1.0 # type: ignore

    def gamma(self) -> T_Num:
        tiempo_seguro = np.maximum(self.T, 1e-10)
        return norm.pdf(self.d1) / (self.S * self.sigma * np.sqrt(tiempo_seguro))

# --- Interfaz Streamlit ---
st.title("Calculadora Avanzada Black-Scholes y Griegas")

col1, col2 = st.columns(2)

with col1:
    
    S_actual = st.slider("Precio Spot (S)", 50.0, 150.0, 100.0, 1.0)
    K = st.slider("Precio Strike (K)", 50.0, 150.0, 100.0, 1.0)
    T = st.slider("Tiempo (T en años)", 0.01, 5.0, 1.0, 0.01)
with col2:
    
    r = st.slider("Tasa (r)", 0.0, 0.20, 0.05, 0.01)
    sigma = st.slider("Volatilidad (σ)", 0.01, 1.0, 0.20, 0.01)

# Instanciamos los modelos para el punto actual
opc_call = MotorBlackScholes(S=S_actual, K=K, T=T, r=r, sigma=sigma, tipo='call')
opc_put = MotorBlackScholes(S=S_actual, K=K, T=T, r=r, sigma=sigma, tipo='put')

st.markdown("### Resultados (Punto Actual)")

res_col1, res_col2 = st.columns(2)

with res_col1:
    st.info(f"**CALL**\n\nPrecio: **${opc_call.precio():.4f}**\n\nDelta ($\Delta$): **{opc_call.delta():.4f}**\n\nGamma ($\Gamma$): **{opc_call.gamma():.4f}**") # type: ignore
with res_col2:
    st.error(f"**PUT**\n\nPrecio: **${opc_put.precio():.4f}**\n\nDelta ($\Delta$): **{opc_put.delta():.4f}**\n\nGamma ($\Gamma$): **{opc_put.gamma():.4f}**") # type: ignore

# Vectores para las gráficas
rango_S = np.linspace(50, 150, 100)
vec_call = MotorBlackScholes(S=rango_S, K=K, T=T, r=r, sigma=sigma, tipo='call')
vec_put = MotorBlackScholes(S=rango_S, K=K, T=T, r=r, sigma=sigma, tipo='put')

# --- Lógica de Renderizado Multigráfica ---
fig, (ax1, ax2, ax3) = plt.subplots(3, 1, figsize=(10, 14), sharex=True)

# 1. Gráfica de Precios
ax1.plot(rango_S, vec_call.precio(), label="Call", color="blue", linewidth=2)
ax1.plot(rango_S, vec_put.precio(), label="Put", color="red", linewidth=2)
ax1.set_title("1. Precio de la Opción ($V$)")
ax1.set_ylabel("Precio")
ax1.legend()
ax1.grid(True, alpha=0.3)

# 2. Gráfica de Delta
ax2.plot(rango_S, vec_call.delta(), label="Delta Call", color="blue", linestyle="-.")
ax2.plot(rango_S, vec_put.delta(), label="Delta Put", color="red", linestyle="-.")
ax2.axhline(0, color='black', linewidth=0.8) # Línea en Y=0
ax2.set_title("2. Sensibilidad Direccional ($\Delta$)") # type: ignore
ax2.set_ylabel("Delta")
ax2.legend()
ax2.grid(True, alpha=0.3)

# 3. Gráfica de Gamma
# Gamma es idéntica para Call y Put, graficamos solo una.
ax3.plot(rango_S, vec_call.gamma(), label="Gamma (Call/Put)", color="purple", linewidth=2)
ax3.set_title("3. Riesgo de Convexidad ($\Gamma$)") # type: ignore
ax3.set_xlabel("Precio Spot del Subyacente (S)")
ax3.set_ylabel("Gamma")
ax3.legend()
ax3.grid(True, alpha=0.3)

# Marcador dinámico del Spot actual en todas las gráficas
for ax in (ax1, ax2, ax3):
    ax.axvline(x=S_actual, color="gray", linestyle="--", alpha=0.7)

# Ajustamos márgenes para que no se superpongan los títulos
plt.tight_layout()
st.pyplot(fig)
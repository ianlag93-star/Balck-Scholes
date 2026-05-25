# Mi Proyecto Python

## Requisitos

- [uv](https://docs.astral.sh/uv/) — gestor de paquetes y entornos para Python

## Instalación

### 1. Instala uv

**Mac/Linux:**
```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

**Windows:**
```powershell
powershell -c "irm https://astral.sh/uv/install.ps1 | iex"
```

### 2. Clona el repositorio

```bash
git clone https://github.com/ianlag93-star/Balck-Scholes.git
cd mi-proyecto
```

### 3. Instala las dependencias

```bash
uv sync
```

Esto crea automáticamente el entorno virtual e instala exactamente las versiones definidas en `uv.lock`.

### 4. Activa el entorno virtual

**Mac/Linux:**
```bash
source .venv/bin/activate
```

**Windows:**
```bash
.venv\Scripts\activate
```

## Por qué uv

| | `uv sync` | `pip install -r requirements.txt` |
|---|---|---|
| Velocidad | Muy rápido (Rust) | Lento |
| Reproducibilidad | Exacta via `uv.lock` | Variable |
| Entorno virtual | Automático | Manual |
| Estándar moderno | Sí (`pyproject.toml`) | No (formato legacy) |

## Estructura del proyecto

```
mi-proyecto/
├── .venv/              # Entorno virtual (no se sube a Git)
├── src/                # Código fuente
├── pyproject.toml      # Configuración del proyecto y dependencias
├── uv.lock             # Lockfile (sí se sube a Git)
└── README.md
```

## Exportar dependencias (opcional)

Si necesitas un `requirements.txt` para entornos sin uv:

```bash
uv export --format requirements-txt > requirements.txt
```

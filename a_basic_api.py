from fastapi import FastAPI

## FastAPI es un microframework moderno para crear APIs rápidas en Python
# Django es más completo pero más pesado.

## FastAPI es el punto de entrada principal del framework
'''
If port 8000 is busy on macOS, you can use another port like 9000.

Example:
uvicorn basic_api:app --reload --port 9000

Then open:
http://127.0.0.1:9000
'''

## Creamos nuestra aplicación
app = FastAPI(
    title="First API with FastAPI",
    description="Example project using Conda and FastAPI",
    version="0.1.0"
)

## Primer endpoint
@app.get("/")  # Endpoint raíz
async def raiz():
    # Endpoint raíz que devuelve un saludo básico
    return {
        "status": "success",
        "data": {
            "message": "Hi there from my FastAPI service"
        }
    }


## Segundo endpoint
@app.get("/greet/{name}")
async def greet(name: str):
    # Endpoint que saluda usando un parámetro dinámico
    print("Endpoint launched correctly in the browser")

    return {
        "status": "success",
        "data": {
            "message": f"Hi {name} from my API!"
        }
    }


## Endpoint adicional útil para APIs reales
@app.get("/health")
async def health_check():
    return {"status": "API running correctly"}


### Usaremos Uvicorn, que es un servidor ASGI (Asynchronous Server Gateway Interface)
# Para verificar si tenemos uvicorn:
# conda list

# Ejecutar la aplicación:
# uvicorn basic_api:app --reload --port 9000

'''
Salida esperada:

INFO:     Waiting for application startup.
INFO:     Application startup complete.
INFO:     127.0.0.1:53798 - "GET / HTTP/1.1" 200 OK

Si necesitas matar un proceso que está usando el puerto:

kill -9 PID

Ejemplo:
kill -9 64418
'''
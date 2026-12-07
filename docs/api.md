# Referencia de la API

Generado por `generar_api_md.py`: cada respuesta es la que el servicio devuelve. No se edita a mano.

Direccion base: http://127.0.0.1:8000

Salvo donde un ejemplo dice otra cosa, las respuestas se obtienen con `ENTORNO=desarrollo`, `SERVICIO_SIMULADO=1`, `PERMITIR_RESPALDO=0` y sin `GEMINI_API_KEY`.

## GET /salud

Comprobar el servicio.

**Respuestas**

| Estado | Significado |
|--------|-------------|
| 200 | Respuesta correcta. |
| 503 | No hay modelo que pueda responder: el cuerpo trae estado error y motivo. |

**Campos de la respuesta**

| Campo | Significado |
|-------|-------------|
| `estado` | ok si hay un modelo que pueda responder; error si no. |
| `modelo_activo` | Modelo que atiende ahora: simulado, real o respaldo. Con estado error, ninguno. |
| `entorno` | Valor de ENTORNO: desarrollo o produccion. |
| `modelo` | configurado si hay GEMINI_API_KEY; sin clave si no. |
| `motivo` | Solo con estado error: por que no hay modelo. |

**Ejemplos**
#### E-01. El servicio esta listo

```
curl -s http://127.0.0.1:8000/salud
```

Respuesta: estado **200**.

```json
{
  "estado": "ok",
  "modelo_activo": "simulado",
  "entorno": "desarrollo",
  "modelo": "sin clave"
}
```

#### E-08. El servicio pide un modelo que no esta disponible

Se obtiene arrancando el servicio con `SERVICIO_SIMULADO=0`, `PERMITIR_RESPALDO=0` y sin `GEMINI_API_KEY`.

```
curl -s http://127.0.0.1:8000/salud
```

Respuesta: estado **503**.

```json
{
  "entorno": "desarrollo",
  "modelo": "sin clave",
  "estado": "error",
  "modelo_activo": "ninguno",
  "motivo": "falta GEMINI_API_KEY"
}
```

## POST /consultas

Consultar los documentos.

**Cuerpo (JSON)**

| Campo | Regla | Descripcion |
|-------|-------|-------------|
| `pregunta` | 3 a 500 caracteres | Pregunta sobre la produccion de avisos, entre 3 y 500 caracteres. |

**Respuestas**

| Estado | Significado |
|--------|-------------|
| 200 | Respuesta correcta. |
| 422 | Entrada invalida. |
| 503 | El modelo no esta disponible. |

**Ejemplos**
#### E-02. Una pregunta que los documentos responden

```
curl -s -X POST http://127.0.0.1:8000/consultas \
  -H "Content-Type: application/json" \
  -d '{"pregunta": "Se puede pagar el video sin un borrador aprobado?"}'
```

En Windows PowerShell, o si prefieres Python:

```
python -c "import httpx2; r = httpx2.post('http://127.0.0.1:8000/consultas', json={'pregunta': 'Se puede pagar el video sin un borrador aprobado?'}); print(r.status_code, r.json())"
```

Respuesta: estado **200**.

```json
{
  "respuesta": "Ningun paso pagado se ejecuta sin un borrador gratuito aprobado por el cliente. El orden es fijo: guion, imagenes, voz de borrador, vista previa y, al final, el video. El video es siempre el ultimo paso, porque es el mas caro de repetir. [1]",
  "fuentes": [
    "reglas_produccion"
  ]
}
```

#### E-03. Una pregunta que los documentos no cubren

```
curl -s -X POST http://127.0.0.1:8000/consultas \
  -H "Content-Type: application/json" \
  -d '{"pregunta": "Cuanto cobra la agencia por un aviso de radio?"}'
```

En Windows PowerShell, o si prefieres Python:

```
python -c "import httpx2; r = httpx2.post('http://127.0.0.1:8000/consultas', json={'pregunta': 'Cuanto cobra la agencia por un aviso de radio?'}); print(r.status_code, r.json())"
```

Respuesta: estado **200**.

```json
{
  "respuesta": "No tengo informacion suficiente y verificada para responder esto.",
  "fuentes": []
}
```

#### E-04. Falta el campo pregunta

```
curl -s -X POST http://127.0.0.1:8000/consultas \
  -H "Content-Type: application/json" \
  -d '{"question": "Se puede pagar sin borrador?"}'
```

En Windows PowerShell, o si prefieres Python:

```
python -c "import httpx2; r = httpx2.post('http://127.0.0.1:8000/consultas', json={'question': 'Se puede pagar sin borrador?'}); print(r.status_code, r.json())"
```

Respuesta: estado **422**.

```json
{
  "codigo": "entrada_invalida",
  "mensaje": "La peticion no cumple el formato esperado.",
  "campos": [
    {
      "campo": "pregunta",
      "problema": "Field required"
    }
  ]
}
```

#### E-09. Una consulta cuando el modelo no esta disponible

Se obtiene arrancando el servicio con `SERVICIO_SIMULADO=0`, `PERMITIR_RESPALDO=0` y sin `GEMINI_API_KEY`.

```
curl -s -X POST http://127.0.0.1:8000/consultas \
  -H "Content-Type: application/json" \
  -d '{"pregunta": "Se puede pagar el video sin un borrador aprobado?"}'
```

En Windows PowerShell, o si prefieres Python:

```
python -c "import httpx2; r = httpx2.post('http://127.0.0.1:8000/consultas', json={'pregunta': 'Se puede pagar el video sin un borrador aprobado?'}); print(r.status_code, r.json())"
```

Respuesta: estado **503**.

```json
{
  "codigo": "modelo_no_disponible",
  "mensaje": "El modelo no esta disponible: falta GEMINI_API_KEY."
}
```

## GET /guiones/{guion_id}/cotizacion

Cotizar un guion.

**Parametro de ruta**

| Nombre | Regla | Descripcion |
|--------|-------|-------------|
| `guion_id` | formato `^GUI-\d{4}$` | Identificador con formato GUI-0000. |

**Respuestas**

| Estado | Significado |
|--------|-------------|
| 200 | Respuesta correcta. |
| 404 | El recurso no existe. |
| 422 | Entrada invalida. |

**Guiones que existen (datos simulados)**

`GUI-1001`, `GUI-1002`. Cualquier otro guion da 404.

**Ejemplos**
#### E-05. Un guion que existe

```
curl -s http://127.0.0.1:8000/guiones/GUI-1001/cotizacion
```

Respuesta: estado **200**.

```json
{
  "guion_id": "GUI-1001",
  "escenas": 4,
  "video_borrador_usd": 1.12,
  "video_final_usd": 2.45,
  "voz_usd": 0.08,
  "total_usd": 3.65
}
```

#### E-06. Un guion que no existe

```
curl -s http://127.0.0.1:8000/guiones/GUI-9999/cotizacion
```

Respuesta: estado **404**.

```json
{
  "codigo": "no_encontrado",
  "mensaje": "No existe el guion GUI-9999."
}
```

#### E-07. Un identificador mal formado

```
curl -s http://127.0.0.1:8000/guiones/1001/cotizacion
```

Respuesta: estado **422**.

```json
{
  "codigo": "entrada_invalida",
  "mensaje": "La peticion no cumple el formato esperado.",
  "campos": [
    {
      "campo": "guion_id",
      "problema": "String should match pattern '^GUI-\\d{4}$'"
    }
  ]
}
```

## Formato de los errores

Todos los errores tienen la misma forma:

| Campo | Descripcion |
|-------|-------------|
| `codigo` | Codigo estable del error. |
| `mensaje` | Explicacion legible del error. |
| `campos` | Detalle por campo, si aplica. |

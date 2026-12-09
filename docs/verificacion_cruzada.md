# Verificacion cruzada del despliegue
Revisor: skynet (autorrevision)
Repositorio revisado: IA_Accenture_Specialization (rama main)
Fecha: 01-12-2026
Se siguió únicamente: README.md

## Resultado por criterio
- VC-1 (clon limpio): PASA - git clone del commit d45808e (tras reorganizar la historia el 2026-12-08, corresponde a 68b6a35) en una carpeta nueva, despues de docker compose down --rmi all; docker compose up -d --build construyo las dos imagenes sin archivos faltantes.
- VC-2 (configuracion documentada): PASA - existe .env.example; cp .env.example .env y la seccion Configuración explica SERVICIO_SIMULADO, GEMINI_API_KEY y ENTORNO.
- VC-3 (arranque con un comando): PASA - docker compose up -d --build levanto api e interfaz; 29 segundos desde el git clone hasta la primera respuesta (CA-08 pide 10 minutos o menos). El tiempo es optimista: --rmi all borra las imagenes pero no la cache de construccion de Docker; en un equipo nuevo el README estima unos 2 minutos.
- VC-4 (servicios sanos y alcanzables): PASA - docker compose ps mostro api e interfaz en healthy; /salud respondio {"estado":"ok","entorno":"desarrollo","modelo":"simulado"} y http://127.0.0.1:8000/docs y http://127.0.0.1:8080 respondieron 200.
- VC-5 (comportamiento verificable): PASA - la pregunta del README respondio con la fuente reglas_produccion, GUI-1001 dio total_usd 3.65 y verificar_stack dio 14 de 14 casos en la API (7 de 7 comprobaciones). Los verificadores corrieron con el entorno de Python del autor, no con uno nuevo instalado desde requirements-dev.txt.
- VC-6 (sin secretos y apagado limpio): PASA - buscar_secretos dio 5 de 5 sobre servicio-avisos/api:0.3; despues de docker compose down no quedo ningun contenedor del proyecto (solo el volumen del indice, como dice el README).

## Hallazgos
Sin hallazgos

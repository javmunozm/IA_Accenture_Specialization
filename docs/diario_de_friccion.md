# Diario de friccion del caso modelo

Proyecto seguido: servicio-ajeno, con un README de seis lineas.
Cada fila es un momento en que me detuve o tuve que adivinar.

| # | Que paso | Que faltaba | Seccion |
|---|----------|-------------|---------|
| 1 | La carpeta src/ trae casi cien archivos y nada dice cuales son el servicio. | Que hay en cada carpeta. | Estructura |
| 2 | El README solo decia "docker compose up". No supe si necesitaba Docker, que version de Python ni que puertos. | Lo que hay que tener antes de empezar. | Requisitos |
| 3 | Con un entorno nuevo, pytest dijo "No module named pytest". | Los pasos de instalacion. | Instalacion |
| 4 | Instale pytest a mano y fallo por langchain_classic. Hay dos archivos de requisitos y nada dice cual. | Que archivo instalar y para que. | Instalacion |
| 5 | Sin Docker no supe como arrancar. Lo encontre en la ultima linea del Dockerfile. | El comando para arrancar sin contenedor. | Como arrancar |
| 6 | /salud respondio "sin clave" y no supe si era un error. | Que debe verse cuando todo va bien. | Como comprobar |
| 7 | El archivo .env.example no se menciona y ninguna variable estaba explicada. | Cada variable, si es secreto y su valor por omision. | Configuracion |
| 8 | No supe que enviar a /consultas: use "question" y dio 422. | Las operaciones y el cuerpo de cada una. | Descripcion |
| 9 | /guiones/1001/cotizacion dio 422. El formato GUI-0000 solo aparecia en el mensaje de error. | El formato del identificador. | Descripcion |
| 10 | "Como reviso el saldo de mi tarjeta?" respondio sobre el saldo del proveedor de video. No supe si era un error. | Lo que se sabe que no hace bien. | Limitaciones |
| 11 | Las respuestas salian literales de los documentos y /salud decia "simulado". Nada lo explicaba. | Por que el modelo es simulado. | Decisiones |
| 12 | Con el puerto 8000 ocupado, uvicorn dijo "solo se permite un uso de cada direccion de socket". | Que hacer cuando el puerto esta ocupado. | Problemas frecuentes |
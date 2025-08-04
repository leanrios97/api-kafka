# Proyecto API Kafka

## Descripción general
Este proyecto es una API sencilla construida con Python y FastAPI que se integra con Apache Kafka para producir y consumir mensajes. Utiliza Docker para ejecutar los servicios de Kafka y Zookeeper, lo que facilita la configuración y prueba de un sistema de colas de mensajes. La API permite enviar mensajes a un topic de Kafka (`messages` por defecto), y un consumidor procesa estos mensajes de forma asíncrona.

## Requisitos previos
- **Docker** y **Docker Compose** instalados.
- **Python 3.8+** instalado para ejecutar la API y el consumidor.
- **WSL2** (si se ejecuta en Windows, asegúrate de que `localhostForwarding=true` esté configurado en `~/.wslconfig`).

## Estructura del proyecto
```
kafka_fastapi_project/
├── src/
│   ├── api/                    # Capa de presentación (FastAPI)
│   │   ├── routes/             # Rutas de la API
│   │   │   └── message.py      # Definición de endpoints
│   │   └── main.py             # Entrada principal de FastAPI
│   ├── application/            # Lógica de negocio
│   │   └── message_service.py  # Servicio para manejar mensajes
│   ├── domain/                 # Modelos de dominio
│   │   └── message.py          # Modelos de datos (Pydantic)
│   ├── infrastructure/         # Implementaciones técnicas (Kafka)
│   │   ├── kafka_producer.py   # Productor de Kafka
│   │   └── kafka_consumer.py   # Consumidor de Kafka
│   └── config/                 # Configuraciones
│       └── settings.py         # Configuración global (Kafka brokers, etc.)
├── docker-compose.yml          # Configuración de Kafka y Zookeeper
├── requirements.txt            # Dependencias de Python
└── README.md                   # Instrucciones del proyecto
```

## Instrucciones de configuración

1. **Instalar dependencias de Python**
   Asegúrate de tener Python 3.8+ instalado, luego instala las dependencias:
   ```bash
   pip install -r requirements.txt
   ```

2. **Configurar el entorno**
   - La configuración de Kafka está definida en `src/config/settings.py`. Por defecto, utiliza:
     ```python
     kafka_bootstrap_servers: str = "127.0.0.1:9092"
     kafka_topic: str = "messages"
     ```
   - Si usas WSL2, es posible que debas reemplazar `127.0.0.1:9092` con la IP del contenedor de Kafka (por ejemplo, `172.20.0.2:9092`). Encuentra la IP con:
     ```bash
     docker inspect api-kafka-kafka-1 | grep IPAddress
     ```

3. **Ejecutar Kafka y Zookeeper**
   - Usa Docker Compose para iniciar los servicios:
     ```bash
     docker-compose up -d
     ```
   - Verifica que los contenedores estén corriendo:
     ```bash
     docker-compose ps
     ```
   - Revisa los logs para asegurarte de que Kafka y Zookeeper iniciaron correctamente:
     ```bash
     docker-compose logs kafka
     docker-compose logs zookeeper
     ```

4. **Ejecutar la aplicación FastAPI**
   - Inicia la API:
     ```bash
     uvicorn src.main:app --host 0.0.0.0 --port 8000
     ```
   - La API estará disponible en `http://localhost:8000`.

5. **Ejecutar el consumidor de Kafka**
   - Inicia el consumidor para procesar mensajes del topic `messages`:
     ```bash
     python -m src.infrastructure.kafka_consumer
     ```

6. **Ejecutar el consumidor en un contenedor Docker (recomendado para WSL2)**
   - Agrega el servicio `app` al `docker-compose.yml` (ver ejemplo en `docker-compose.yml`).
   - Construye y ejecuta:
     ```bash
     docker-compose build
     docker-compose up -d
     ```

## Crear un topic de Kafka manualmente
Si el topic `messages` (o cualquier otro topic) no se crea automáticamente, puedes crearlo manualmente usando las herramientas de línea de comandos de Kafka.

1. **Acceder al contenedor de Kafka**
   ```bash
   docker exec -it api-kafka-kafka-1 bash
   ```

2. **Crear el topic**
   Ejecuta el siguiente comando para crear un topic llamado `messages` con 1 partición y un factor de replicación de 1:
   ```bash
   kafka-topics --create --topic messages --bootstrap-server 127.0.0.1:9092 --partitions 1 --replication-factor 1
   ```

3. **Verificar el topic**
   Lista todos los topics para confirmar la creación:
   ```bash
   kafka-topics --list --bootstrap-server 127.0.0.1:9092
   ```
   Deberías ver `messages` en la salida.

4. **Salir del contenedor**
   ```bash
   exit
   ```

**Nota**: Si `KAFKA_AUTO_CREATE_TOPICS_ENABLE` está configurado como `"true"` en `docker-compose.yml`, el topic se creará automáticamente cuando un productor o consumidor intente usarlo. Sin embargo, la creación manual es útil para asegurar que el topic exista con configuraciones específicas.

## Probar la API
- Envía un mensaje al topic de Kafka a través de la API:
  ```bash
  curl -X POST "http://localhost:8000/messages/" -H "Content-Type: application/json" -d '{"content": "¡Hola, Kafka!"}'
  ```
- El consumidor (ejecutado con `python -m src.infrastructure.kafka_consumer` o en el contenedor `app`) debería imprimir el mensaje en la consola.


## Dependencias
- **Python**: `fastapi`, `uvicorn`, `confluent-kafka==2.5.3`, `pydantic`
- **Imágenes de Docker**: `confluentinc/cp-zookeeper:7.9.1`, `confluentinc/cp-kafka:7.9.1`

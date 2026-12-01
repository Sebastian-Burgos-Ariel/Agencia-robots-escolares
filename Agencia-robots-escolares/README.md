\# 🤖 Sistema de Gestión y Análisis de Kits de Robótica - Jujuy



Proyecto integral de ingeniería de datos y visualización desarrollado para gestionar, registrar y analizar territorialmente la distribución de kits de robótica educativa en establecimientos escolares de la provincia de Jujuy.



\## Objetivos del Proyecto



\* Centralizar el registro de entregas de kits de robótica por escuela, localidad, departamento y eje temático en una base de datos relacional normalizada.

\* Proveer una interfaz web operativa para la carga validada de nuevas entregas y la consulta de indicadores clave (KPIs) en tiempo real.

\* Garantizar la portabilidad y reproducibilidad del entorno mediante contenedores aislados en Docker.



\## Arquitectura y Tecnologías



\* \*\*Base de Datos:\*\* PostgreSQL (esquema relacional con integridad referencial y carga inicial automatizada).

\* \*\*Aplicación Web y Dashboard:\*\* Python, Streamlit y Plotly (sistema de autenticación, formularios de carga e indicadores territoriales).

\* \*\*Orquestación e Infraestructura:\*\* Docker y Docker Compose.



\## Estructura del Proyecto



\* `app/`: Código fuente de la aplicación en Streamlit (`app.py`), `Dockerfile` y dependencias (`requirements.txt`).

\* `data/`: Datasets procesados y limpios utilizados para poblar la base de datos.

\* `database/`: Scripts SQL de definición de tablas y carga inicial de registros.

\* `docker/`: Archivo de orquestación `docker-compose.yml` y plantilla de variables de entorno `.env.example`.

\* `docs/`: Diagramas del modelo entidad-relación y capturas del sistema.



\## Cómo ejecutar el proyecto localmente



1\. Clonar o descargar este repositorio en la computadora.

2\. Ingresar a la carpeta `docker/`, duplicar el archivo `.env.example` y renombrar la copia como `.env`.

3\. Abrir una terminal dentro de la carpeta `docker/` y levantar los servicios:

&#x20;  ```bash

&#x20;  docker compose up -d --build


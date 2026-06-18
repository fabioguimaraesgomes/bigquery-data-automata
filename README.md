# ⚙️ BigQuery Data Automata: Serverless Financial Injection

Este repositorio define la arquitectura basal para la inyección autónoma y aséptica de registros financieros en Google Cloud Platform (GCP).

## 🏗️ Anatomía del Sistema
- **Almacén de Datos:** Google BigQuery (Serverless).
- **Lógica de Ejecución:** Python 3.x (API de Google Cloud).
- **Modelo de Entropía:** Generación y estructuración de transacciones internacionales (UUID, Timestamp ISO, Divisa, Volumen de Capital, Origen, Nivel de Riesgo Algorítmico).

## 🚀 Flujo Operativo
El autómata `inyector.py` elude la intervención humana y la fricción manual:
1. Absorbe credenciales de administrador de forma implícita desde el entorno GCP.
2. Sintetiza matrices de datos simulando el ruido del mercado global.
3. Ejecuta una inyección de inserción masiva (`insert_rows_json`) detonando los paquetes directamente en el esquema de la tabla objetivo.

## 🛡️ Propósito Arquitectónico
Demostración empírica de Infraestructura como Código (IaC) y automatización de flujos de datos. Diseñado para garantizar aislamiento operativo, reducir latencia humana y soportar escalabilidad masiva sin mantenimiento de servidores físicos.

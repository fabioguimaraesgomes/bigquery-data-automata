from google.cloud import bigquery
import uuid
import datetime
import random

# El autómata asume el control usando credenciales de GCP
client = bigquery.Client(project='data-engineering-alfa')
table_id = "data-engineering-alfa.operaciones_financieras.transacciones_remotas"

# Matrices de entropía para simular fricción global
divisas = ['USD', 'EUR', 'BRL', 'JPY', 'GBP']
paises = ['USA', 'RUS', 'BRA', 'JPN', 'GBR']
riesgos = ['BAJO', 'MEDIO', 'ALTO']

paquete_datos = []
for _ in range(5):
    paquete_datos.append({
        "id_transaccion": str(uuid.uuid4()),
        "fecha_hora": datetime.datetime.utcnow().isoformat(),
        "divisa": random.choice(divisas),
        "monto": round(random.uniform(50.0, 950000.0), 2),
        "pais_origen": random.choice(paises),
        "estado_riesgo": random.choice(riesgos)
    })

# Disparo directo a la bóveda
errores = client.insert_rows_json(table_id, paquete_datos)

if not errores:
    print("Inyección aséptica completada. 5 registros autónomos añadidos al búnker.")
else:
    print("Fisura en la estructura:", errores)

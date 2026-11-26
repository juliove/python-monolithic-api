#!/usr/bin/env python3
"""
Script para crear base de datos automáticamente
"""
import psycopg2
from psycopg2.extensions import ISOLATION_LEVEL_AUTOCOMMIT
from services.Pythonapi.Api.config import Settings

def create_database():
    """Crear base de datos si no existe"""
    settings = Settings()
    
    # Extraer nombre de la BD de la URL
    db_name = settings.DATABASE_URL.split('/')[-1]
    
    # Conectarse a PostgreSQL (sin especificar BD)
    conn_string = settings.DATABASE_URL.rsplit('/', 1)[0] + '/postgres'
    
    try:
        conn = psycopg2.connect(conn_string)
        conn.set_isolation_level(ISOLATION_LEVEL_AUTOCOMMIT)
        cursor = conn.cursor()
        
        # Verificar si la BD existe
        cursor.execute("SELECT 1 FROM pg_database WHERE datname = %s", (db_name,))
        exists = cursor.fetchone()
        
        if not exists:
            # Crear base de datos
            cursor.execute(f'CREATE DATABASE "{db_name}"')
            print(f"✅ Base de datos '{db_name}' creada exitosamente")
        else:
            print(f"✅ Base de datos '{db_name}' ya existe")
            
        conn.close()
        
    except Exception as e:
        print(f"❌ Error creando base de datos: {e}")

if __name__ == "__main__":
    create_database()

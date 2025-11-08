import psycopg2 # Importa la librería para conectarse a PostgreSQL

def conectar(): # Función para conectar a la base de datos PostgreSQL
    try: #Intenta ejecutar el siguiente bloque de código
        conexión= psycopg2.connect( # Establece la conexión con la base de datos 
            host= "localhost", # Dirección del servidor de la base de datos
            database= "postgres", # Nombre de la base de datos
            user= "postgres", # Nombre de usuario
            password= "123456",  # Contraseña del usuario 
        )  
        print ("Que la conexión fue exitosa") 
        return conexión #Devuelve el objeto de conexión
    except Exception as e: # Captura cualquier excepción
        print ("Ocurrió un error al conectar a la base de datos:")

if __name__ == "__main__": # Verifica si el documento se está ejecutando directamente
    conectar()

#EJEMPLO NO APLICA PARA EL PROYECTO
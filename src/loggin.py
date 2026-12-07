import logging
import os
from datetime import datetime


#Ruta donde se almacenara los losg es una carpeta
                           #Ruta       #Carpeta
ruta_logs  = os.path.join(os.getcwd(), 'logs')
os.makedirs(ruta_logs, exist_ok= True)

#ruta del archivo final el cual almacenara los logs y secuencia de eventos
Nombre = f"{datetime.now().strftime('%m_%d_%Y_%H_%M_%S')}.log" #pude ser log o txt 

#Ruta del archivo se crea dentro de los losg
ruta_archivo = os.path.join(ruta_logs, Nombre)
ruta_archivo


#Configuramos el sistema de registro
#esto creara el archivo txt deon almacera lasecuenci de los logs
logging.basicConfig(
    filename= ruta_archivo,
    format="[ %(asctime)s ] %(lineno)d %(name)s - %(levelname)s - %(message)s",
    level= logging.INFO
)



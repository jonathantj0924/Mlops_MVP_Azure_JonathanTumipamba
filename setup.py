from setuptools import find_packages, setup


#eliminar el menos -e. para evitar bucle

eliminar_valor_e = "-e ."

def leer_requirement(file_path: str)-> list[str]:
    """
        leee el paquete txt y los transforma a lsiat para pasarselo a install 
        requires e instale todas las libreris y el proyecto como paquete
    """
    requisitos = []
    with open(file_path) as file_obj:
        requisitos =  file_obj.readlines()
        requisitos = [i.replace("\n", " ") for i in requisitos] # remplazamos las \n que viene por defecto al leer el archivo

        if eliminar_valor_e in requisitos:
            requisitos.remove(eliminar_valor_e)



setup(
    name = "Proyecto de mlops - Despliegue de Azure",
    version = "0.0.1",
    author = 'Jonathan',
    install_requires = leer_requirement('requirements.txt'),
    packages=find_packages()
)
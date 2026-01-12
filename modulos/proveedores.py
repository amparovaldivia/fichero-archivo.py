import json #libreria json 


#  MEMORIA RAM (Variables) 
proveedores = []#array proveedores

def agregar_proveedor(nombre, ubicacion):  #funcion agregar_proveedor parametros exigidos.
    # Crear el diccionario (la ficha)
    nuevo_proveedor = {
        "nombre": nombre,
        "ubicacion": ubicacion,
    
    }
    proveedores.append(nuevo_proveedor)  #agregar.append
    print(f"Proveedor {nombre} confirmacion de exito.")
    
def imprimir_proveedores():
    print(proveedores)

def guardar_en_archivo_proveedores():
    # Paso de RAM a DISCO
    with open("proveedores.json", "w") as archivo:  #abrir lo que esta entre parentesis y escribir 'w'
        json.dump(proveedores, archivo, indent=4) #volcar en archivo .json lo que esta en la variable proveedores, en el archivo con identacion 4 espacios.
    print("Datos guardados en proveedores.json")

def cargar_desde_archivo_proveedores():
    # Paso de DISCO a RAM.
    # (Usar global para actualizar la lista de arriba)
    global proveedores 
    try:
        with open("proveedores.json", "r") as archivo:
            proveedores = json.load(archivo)
        print("Datos cargados correctamente.")
    except FileNotFoundError:
        print("El archivo no existe, empezamos desde cero.")



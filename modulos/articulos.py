import json #libreria json 


#  MEMORIA RAM (Variables) 
articulos = []#array proveedores

def agregar_articulo(nombre, categoria, precio, nombre_proveedor):  #funcion agregar_proveedor parametros exigidos.
    # Crear el diccionario (la ficha)
    nuevo_articulo = {
        "nombre": nombre,
        "categoria": categoria,
        "precio":precio,
        "nombre_proveedor":nombre_proveedor
    
    }
    articulos.append(nuevo_articulo)  #agregar.append
    print(f"articulo {nombre} confirmacion de exito.")

def imprimir_articulos():
    print(articulos)

def guardar_en_archivo_articulo():
    # Paso de RAM a DISCO
    with open("articulos.json", "w") as archivo:  #abrir lo que esta entre parentesis y escribir 'w'
        json.dump(articulos, archivo, indent=4) #volcar en archivo .json lo que esta en la variable proveedores, en el archivo con identacion 4 espacios.
    print("Datos guardados en articulos.json")

def cargar_desde_archivo_articulos():
    # Paso de DISCO a RAM.
    # (Usar global para actualizar la lista de arriba)
    global articulos
    try:
        with open("articulos.json", "r") as archivo:
            articulos = json.load(archivo)
        print("Datos cargados correctamente.")
    except FileNotFoundError:
        print("El archivo no existe, empezamos desde cero.")



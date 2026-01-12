from modulos.articulos import *
from modulos.proveedores import *
if __name__ == "__main__":
    while True:
        print('bienvenido a Evian')
        print('eleccion 1 articulos')
        print('eleccion 2 proveedores')
        print('si desea imprimir los articulos existentes presione 3')
        print('si quiere mostrar los proveedores ingrese 4')
        print('si desea salir del programa presione 5')
    
    

        try:
            eleccion=int(input('elija una opcion 1 ,2, 3, 4, 5 ' ))
            if eleccion!=1 and eleccion!=2 and eleccion!=3 and eleccion!=4 and eleccion!=5:
                continue
        
            if eleccion==1:
                cargar_desde_archivo_articulos()
                print("\n>> Ingrese los datos del nuevo artículo:")
                try :
                    nombre = input("Nombre: ")
                    categoria = input("Categoría: ")
                    precio = int(input("Precio: ")) 
                    proveedor = input("Proveedor : ")
                    agregar_articulo(nombre, categoria, precio, proveedor)
                    guardar_en_archivo_articulo() 
                    print('el archivo ha sido agregado')
                except ValueError:
                    # Si falla el int() del precio, llega aquí y no se rompe el programa
                    print("El precio debe ser un número entero. Intente de nuevo.")
            elif eleccion==2:
                cargar_desde_archivo_proveedores()
                print("\n>> Ingrese los datos del nuevo proveedor:")
                nombre = input("Nombre empresa: ")
                ubicacion = input("Ubicación: ")
                agregar_proveedor(nombre, ubicacion)
                guardar_en_archivo_proveedores() 
                print ('el archivo ha sido agregado') 
            elif eleccion==3:
                cargar_desde_archivo_articulos()
                imprimir_articulos()
            elif eleccion==4:

                imprimir_proveedores()
                cargar_desde_archivo_proveedores()
            elif eleccion==5:
                print("Saliendo del sistema...")
                break
            else:
                # Si pone 6, 7, 8... entrara 
                print("Opción no válida, por favor elija entre 1 y 5.")

        except ValueError:
            print('Error: Debe ingresar un numero entero.')
    



# inventario.py
import os
# Importamos la clase Producto para poder crear y manejar objetos Producto
from producto import Producto


class Inventario:
    """
    Clase para gestionar la colección de objetos Producto.
    Utiliza un diccionario para almacenar productos y maneja la carga/guardado en archivo CSV.
    """

    # Nombre del archivo para la persistencia de datos (Requisito: Manejo de archivos)
    NOMBRE_ARCHIVO = "inventario_datos.csv"

    def __init__(self):
        # Colección (Requisito: Usar una colección): Diccionario donde la clave es el ID.
        self.productos = {}
        self._cargar_inventario()
        self._inicializar_con_datos_ejemplo()

    # --- Inicialización con Datos Reales de Ejemplo ---
    def _inicializar_con_datos_ejemplo(self):
        """Agrega datos iniciales si el inventario está vacío después de intentar cargar."""
        if not self.productos:
            print("Inventario vacío. Inicializando con datos de ejemplo...")
            datos_iniciales = [
                Producto("GPU3060", "NVIDIA GeForce RTX 3060", 15, 450.99),
                Producto("SSD1TB", "Samsung SSD 1TB NVMe", 50, 89.50),
                Producto("RAM16G", "Memoria DDR4 16GB Kit", 30, 65.00),
                Producto("MBLENO", "Mouse Óptico Lenovo", 120, 12.75)
            ]
            for p in datos_iniciales:
                self.productos[p.get_id()] = p
            self.guardar_inventario()  # Guarda estos datos inmediatamente
            print("Datos de ejemplo cargados y guardados.")

    # --- Métodos de Archivo (Guardar y Cargar) ---
    def _cargar_inventario(self):
        """Carga los productos desde el archivo CSV al diccionario 'self.productos'."""
        if not os.path.exists(self.NOMBRE_ARCHIVO):
            return

        with open(self.NOMBRE_ARCHIVO, 'r') as f:
            for linea in f:
                try:
                    # Formato esperado: ID,nombre,cantidad,precio (usando el __repr__ de Producto)
                    datos = linea.strip().split(',')
                    if len(datos) == 4:
                        id_prod, nombre, cantidad, precio = datos
                        # Creamos un objeto Producto a partir de la línea leída
                        producto_obj = Producto(id_prod, nombre, cantidad, precio)
                        self.productos[id_prod] = producto_obj
                except Exception as e:
                    # Manejo de errores de lectura de línea
                    print(f"Advertencia: Error al cargar línea '{linea.strip()}'. Se ignora. Detalle: {e}")

    def guardar_inventario(self):
        """Guarda el estado actual del diccionario en el archivo CSV."""
        with open(self.NOMBRE_ARCHIVO, 'w') as f:
            for producto in self.productos.values():
                # Escribe la representación CSV del objeto Producto
                f.write(repr(producto) + '\n')

    # --- Métodos CRUD (Requisitos) ---

    def agregar_producto(self, producto_obj):
        """Agrega un nuevo Producto al inventario."""
        id_prod = producto_obj.get_id()
        if id_prod in self.productos:
            return False, f"El ID '{id_prod}' ya existe. No se puede agregar."

        self.productos[id_prod] = producto_obj
        self.guardar_inventario()
        return True, "Producto agregado exitosamente."

    def eliminar_producto(self, id_prod):
        """Elimina un producto del inventario por su ID."""
        if id_prod in self.productos:
            del self.productos[id_prod]
            self.guardar_inventario()
            return True, f"Producto con ID '{id_prod}' eliminado."
        return False, f"El ID '{id_prod}' no existe para eliminar."

    def modificar_producto(self, id_prod, nombre, cantidad, precio):
        """Modifica los atributos de un producto existente."""
        if id_prod in self.productos:
            producto = self.productos[id_prod]
            # Usamos los setters de la clase Producto para actualizar los valores
            producto.set_nombre(nombre)
            producto.set_cantidad(cantidad)
            producto.set_precio(precio)
            self.guardar_inventario()
            return True, f"Producto con ID '{id_prod}' modificado."
        return False, f"El ID '{id_prod}' no existe para modificar."

    def mostrar_todos_los_productos(self):
        """Retorna una lista de tuplas con los datos, ideal para mostrar en el Treeview de Tkinter."""
        lista_productos = []
        # Iteramos sobre los valores del diccionario (los objetos Producto)
        for p in self.productos.values():
            lista_productos.append((p.get_id(), p.get_nombre(), p.get_cantidad(), p.get_precio()))
        return lista_productos


# --- Ejemplo de uso y prueba de la clase ---
if __name__ == "__main__":

    # Instanciamos el inventario (esto carga o inicializa los datos)
    mi_inventario = Inventario()

    print("\n--- Estado Inicial del Inventario ---")
    for id_prod, nombre, cantidad, precio in mi_inventario.mostrar_todos_los_productos():
        print(f"ID: {id_prod}, Nombre: {nombre}, Stock: {cantidad}, Precio: ${precio:.2f}")

    # Prueba: Agregar un producto nuevo
    nuevo = Producto("HPELITE", "Laptop HP EliteBook", 10, 1199.99)
    exito, mensaje = mi_inventario.agregar_producto(nuevo)
    print(f"\nOperación Agregar: {mensaje}")

    # Prueba: Modificar un producto existente (ej. RAM16G)
    id_modificar = "RAM16G"
    exito, mensaje = mi_inventario.modificar_producto(id_modificar, "Memoria DDR4 16GB Kit", 40, 70.00)
    print(f"Operación Modificar: {mensaje}")

    # Prueba: Eliminar un producto (ej. MBLENO)
    id_eliminar = "MBLENO"
    exito, mensaje = mi_inventario.eliminar_producto(id_eliminar)
    print(f"Operación Eliminar: {mensaje}")

    print("\n--- Estado Final del Inventario ---")
    for id_prod, nombre, cantidad, precio in mi_inventario.mostrar_todos_los_productos():
        print(f"ID: {id_prod}, Nombre: {nombre}, Stock: {cantidad}, Precio: ${precio:.2f}")

    # Verifica el archivo 'inventario_datos.csv' para ver la persistencia.
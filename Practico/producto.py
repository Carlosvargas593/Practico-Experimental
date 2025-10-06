# producto.py

class Producto:
    """
    Clase para representar un Producto en el inventario.
    Implementa el manejo de atributos, getters, setters y representaciones.
    """

    def __init__(self, id_prod, nombre, cantidad, precio):
        """Constructor para inicializar los atributos del producto."""
        # Atributos: Usamos '_' para indicar que son internos de la clase.
        self._id = str(id_prod)
        self._nombre = str(nombre)
        self._cantidad = int(cantidad)
        self._precio = float(precio)

    # --- Getters (Métodos para obtener el valor de los atributos) ---
    def get_id(self):
        """Retorna el ID del producto."""
        return self._id

    def get_nombre(self):
        """Retorna el nombre del producto."""
        return self._nombre

    def get_cantidad(self):
        """Retorna la cantidad (stock) del producto."""
        return self._cantidad

    def get_precio(self):
        """Retorna el precio unitario del producto."""
        return self._precio

    # --- Setters (Métodos para modificar el valor de los atributos) ---
    def set_nombre(self, nuevo_nombre):
        """Establece un nuevo nombre para el producto."""
        self._nombre = str(nuevo_nombre)

    def set_cantidad(self, nueva_cantidad):
        """Establece una nueva cantidad (stock), asegurando que sea un entero."""
        self._cantidad = int(nueva_cantidad)

    def set_precio(self, nuevo_precio):
        """Establece un nuevo precio, asegurando que sea un flotante."""
        self._precio = float(nuevo_precio)

    # --- Representaciones de Producto ---
    def __str__(self):
        """
        Método mágico para la representación de cadena legible para el usuario.
        Ejemplo de salida en consola.
        """
        return f"ID: {self._id} | Nombre: {self._nombre} | Stock: {self._cantidad} unidades | Precio: ${self._precio:.2f}"

    def __repr__(self):
        """
        Método mágico para la representación "oficial" (usado para debugging y persistencia).
        Formato CSV simple: ID,nombre,cantidad,precio.
        """
        return f"{self._id},{self._nombre},{self._cantidad},{self._precio}"


# --- Ejemplo de uso y prueba de la clase ---
if __name__ == "__main__":
    # Creación de instancias (productos con datos reales de ejemplo)
    producto1 = Producto(id_prod="P001", nombre="Laptop i5", cantidad=25, precio=850.50)
    producto2 = Producto(id_prod="P002", nombre="Teclado Mecánico", cantidad=150, precio=45.99)

    print("--- Productos Creados ---")
    print(producto1)
    print(producto2)

    # Prueba de Getters
    print(f"\n--- Prueba de Getters (P001) ---")
    print(f"ID: {producto1.get_id()}")
    print(f"Precio: ${producto1.get_precio():.2f}")

    # Prueba de Setters
    print(f"\n--- Prueba de Setters (P002) ---")
    producto2.set_cantidad(producto2.get_cantidad() - 50)  # Venta de 50 unidades
    producto2.set_precio(50.00)  # Nuevo precio
    print("Cantidad actualizada (Venta de 50):", producto2.get_cantidad())
    print("Precio actualizado:", producto2.get_precio())
    print("Producto P002 después de la actualización:", producto2)

    # Prueba de la representación para persistencia (__repr__)
    print(f"\n--- Representación para Archivo (P001) ---")
    print(repr(producto1))
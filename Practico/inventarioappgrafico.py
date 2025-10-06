# main_app.py
import tkinter as tk
from tkinter import ttk, messagebox
# Importar las clases de los archivos de negocio
from inventario import Inventario
from producto import Producto


class InventarioApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Sistema de Gestión de Inventario - POO & Tkinter")
        self.root.geometry("600x400")

        # Inicializa la clase de negocio (carga los datos del archivo o los inicializa)
        self.inventario = Inventario()

        # Configuración de Atajos de Teclado Globales (Requisito)
        self.root.bind('<Escape>', self.salir_aplicacion)

        self._configurar_ventana_principal()

    def _limpiar_frames(self):
        """Destruye el contenido de la ventana principal para cambiar de vista."""
        for widget in self.root.winfo_children():
            # Evita destruir el menú si ya está configurado
            if widget.winfo_class() != 'Menu':
                widget.destroy()

    # --- Pantalla Principal (Requisito) ---
    def _configurar_ventana_principal(self):
        """Muestra la pantalla de bienvenida con información del estudiante."""
        self._limpiar_frames()

        self.frame_principal = ttk.Frame(self.root, padding="30")
        self.frame_principal.pack(fill='both', expand=True)

        ttk.Label(self.frame_principal, text="📦 GESTIÓN DE INVENTARIO 📋",
                  font=("Helvetica", 18, "bold"), foreground="#004d40").pack(pady=20)

        # Información del estudiante (Datos de ejemplo)
        ttk.Label(self.frame_principal, text="--- Información del Estudiante ---",
                  font=("Helvetica", 12, "italic")).pack(pady=10)

        info_frame = ttk.Frame(self.frame_principal)
        info_frame.pack(pady=5, padx=50, anchor='w')

        ttk.Label(info_frame, text="👤 Nombre:").grid(row=0, column=0, sticky='w', padx=5, pady=2)
        ttk.Label(info_frame, text="Carlos Eduardo Vargas", font=("Helvetica", 10, "bold")).grid(row=0, column=1,
                                                                                                    sticky='w')

        ttk.Label(info_frame, text="🎓 Carrera:").grid(row=1, column=0, sticky='w', padx=5, pady=2)
        ttk.Label(info_frame, text="Tecnologias de la Informacion").grid(row=1, column=1, sticky='w')

        ttk.Label(info_frame, text="📚 Semestre:").grid(row=2, column=0, sticky='w', padx=5, pady=2)
        ttk.Label(info_frame, text="Segundo Semestre").grid(row=2, column=1, sticky='w')

        # Configuración del Menú (Requisito)
        self._configurar_menu()

    def _configurar_menu(self):
        """Crea el menú con las opciones 'Productos' y 'Salir'."""
        menubar = tk.Menu(self.root)
        self.root.config(menu=menubar)

        opciones_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Opciones", menu=opciones_menu)

        # Opción para abrir el formulario CRUD (Requisito)
        opciones_menu.add_command(label="Productos (CRUD)", command=self.mostrar_crud_productos)
        opciones_menu.add_separator()
        opciones_menu.add_command(label="Salir", command=self.salir_aplicacion)

    def salir_aplicacion(self, event=None):
        """Cierra la aplicación, manejando el atajo de teclado 'Escape'."""
        if messagebox.askyesno("Salir", "¿Estás seguro de que quieres salir?"):
            self.root.destroy()

    # --- Formulario CRUD de Productos (Requisito) ---
    def mostrar_crud_productos(self):
        """Abre la ventana Toplevel para las operaciones CRUD de Productos."""

        # Crear la ventana secundaria (Toplevel)
        self.ventana_crud = tk.Toplevel(self.root)
        self.ventana_crud.title("Gestión de Productos")
        self.ventana_crud.geometry("750x550")

        # Oculta la principal y se centra en el CRUD
        self.root.withdraw()
        self.ventana_crud.protocol("WM_DELETE_WINDOW", self._cerrar_crud)

        # Variables de control para las entradas (Requisito: Ingresar, Modificar)
        self.id_var = tk.StringVar()
        self.nombre_var = tk.StringVar()
        self.cantidad_var = tk.StringVar()
        self.precio_var = tk.StringVar()

        # --- FRAME DE ENTRADAS ---
        frame_entradas = ttk.LabelFrame(self.ventana_crud, text="Datos del Producto", padding="10")
        frame_entradas.pack(pady=10, padx=10, fill='x')

        campos = ["ID", "Nombre", "Cantidad", "Precio"]
        variables = [self.id_var, self.nombre_var, self.cantidad_var, self.precio_var]

        for i, (campo, var) in enumerate(zip(campos, variables)):
            ttk.Label(frame_entradas, text=f"{campo}:").grid(row=i, column=0, padx=5, pady=3, sticky='w')
            entry = ttk.Entry(frame_entradas, textvariable=var, width=30)
            entry.grid(row=i, column=1, padx=5, pady=3, sticky='ew')
            if campo == "ID":
                self.entry_id = entry  # Guardamos referencia para bloquearlo en Modificar

        frame_entradas.grid_columnconfigure(1, weight=1)

        # --- FRAME DE BOTONES CRUD ---
        frame_botones = ttk.Frame(self.ventana_crud, padding="10")
        frame_botones.pack(pady=5, padx=10, fill='x')

        ttk.Button(frame_botones, text="➕ Ingresar Producto", command=self._ingresar_producto).pack(side=tk.LEFT,
                                                                                                    padx=5)
        ttk.Button(frame_botones, text="✏️ Modificar Producto", command=self._modificar_producto).pack(side=tk.LEFT,
                                                                                                       padx=5)
        ttk.Button(frame_botones, text="🗑️ Eliminar Seleccionado", command=self._eliminar_producto).pack(side=tk.LEFT,
                                                                                                         padx=15)
        ttk.Button(frame_botones, text="🧹 Limpiar Campos", command=self._limpiar_campos).pack(side=tk.RIGHT, padx=5)

        # --- TREEVIEW (Listar Productos - Requisito) ---
        self.tree = ttk.Treeview(self.ventana_crud, columns=("ID", "Nombre", "Cantidad", "Precio"), show="headings")
        self.tree.heading("ID", text="ID")
        self.tree.heading("Nombre", text="Nombre del Producto")
        self.tree.heading("Cantidad", text="Cantidad", anchor='e')
        self.tree.heading("Precio", text="Precio ($)", anchor='e')

        self.tree.column("ID", width=70, anchor='center')
        self.tree.column("Nombre", width=250, anchor='w')
        self.tree.column("Cantidad", width=100, anchor='e')
        self.tree.column("Precio", width=100, anchor='e')

        v_scrollbar = ttk.Scrollbar(self.ventana_crud, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=v_scrollbar.set)

        v_scrollbar.pack(side='right', fill='y')
        self.tree.pack(fill='both', expand=True, padx=10, pady=10)

        # Manejo de Eventos y Atajos (Requisito)
        self.tree.bind('<<TreeviewSelect>>', self._cargar_producto_seleccionado)
        self.ventana_crud.bind('<Delete>', self._eliminar_producto_con_tecla)
        self.ventana_crud.bind('<d>', self._eliminar_producto_con_tecla)

        self._actualizar_treeview()

    def _cerrar_crud(self):
        """Maneja el cierre de la ventana CRUD, restaurando la principal."""
        self.ventana_crud.destroy()
        self.root.deiconify()  # Muestra la ventana principal

    # --- Lógica de Manejo de Eventos CRUD ---
    def _validar_entradas(self):
        """Valida que los campos numéricos sean correctos."""
        try:
            id_prod = self.id_var.get().strip()
            nombre = self.nombre_var.get().strip()
            cantidad_str = self.cantidad_var.get().strip()
            precio_str = self.precio_var.get().strip()

            if not all([id_prod, nombre, cantidad_str, precio_str]):
                messagebox.showerror("Validación", "Todos los campos son obligatorios.")
                return None

            cantidad = int(cantidad_str)
            precio = float(precio_str)

            if cantidad < 0 or precio < 0:
                messagebox.showerror("Validación", "Cantidad y Precio deben ser números positivos.")
                return None

            return id_prod, nombre, cantidad, precio

        except ValueError:
            messagebox.showerror("Error de Tipo", "Cantidad y Precio deben ser números válidos.")
            return None

    def _ingresar_producto(self):
        """Maneja el 'Ingresar Producto'."""
        datos = self._validar_entradas()
        if not datos: return

        id_prod, nombre, cantidad, precio = datos
        nuevo_producto = Producto(id_prod, nombre, cantidad, precio)

        exito, mensaje = self.inventario.agregar_producto(nuevo_producto)

        if exito:
            messagebox.showinfo("Éxito", mensaje)
            self._limpiar_campos()
            self._actualizar_treeview()
        else:
            messagebox.showerror("Error de Ingreso", mensaje)

    def _modificar_producto(self):
        """Maneja el 'Modificar Producto'."""
        # Se requiere haber seleccionado un producto (ID bloqueado)
        if self.entry_id.cget('state') != 'readonly':
            messagebox.showwarning("Modificación", "Selecciona un producto de la lista para modificar.")
            return

        datos = self._validar_entradas()
        if not datos: return

        id_prod, nombre, cantidad, precio = datos

        exito, mensaje = self.inventario.modificar_producto(id_prod, nombre, cantidad, precio)

        if exito:
            messagebox.showinfo("Éxito", mensaje)
            self._limpiar_campos()
            self._actualizar_treeview()
        else:
            messagebox.showerror("Error de Modificación", mensaje)

    def _eliminar_producto(self):
        """Maneja el clic en el botón Eliminar."""
        seleccion = self.tree.selection()
        if not seleccion:
            messagebox.showwarning("Advertencia", "Selecciona un producto para eliminar.")
            return

        id_a_eliminar = self.tree.item(seleccion[0], 'values')[0]
        self._confirmar_eliminar(id_a_eliminar)

    def _eliminar_producto_con_tecla(self, event):
        """Maneja el atajo de teclado 'Delete' o 'd'."""
        seleccion = self.tree.selection()
        if seleccion:
            id_a_eliminar = self.tree.item(seleccion[0], 'values')[0]
            self._confirmar_eliminar(id_a_eliminar)

    def _confirmar_eliminar(self, id_prod):
        if messagebox.askyesno("Confirmar Eliminación", f"¿Seguro que desea eliminar el producto con ID {id_prod}?"):
            exito, mensaje = self.inventario.eliminar_producto(id_prod)
            if exito:
                messagebox.showinfo("Éxito", mensaje)
                self._limpiar_campos()
                self._actualizar_treeview()
            else:
                messagebox.showerror("Error de Eliminación", mensaje)

    def _cargar_producto_seleccionado(self, event):
        """Carga los datos del producto seleccionado a los campos de entrada."""
        seleccion = self.tree.selection()
        if seleccion:
            valores = self.tree.item(seleccion[0], 'values')
            self.id_var.set(valores[0])
            self.nombre_var.set(valores[1])
            self.cantidad_var.set(valores[2])
            self.precio_var.set(valores[3])

            # Bloquea el ID para asegurar que solo se está modificando el producto existente
            self.entry_id.config(state='readonly')

    def _limpiar_campos(self):
        """Limpia los campos y desbloquea el ID."""
        self.id_var.set("")
        self.nombre_var.set("")
        self.cantidad_var.set("")
        self.precio_var.set("")
        self.entry_id.config(state='normal')
        self.tree.selection_remove(self.tree.selection())

    def _actualizar_treeview(self):
        """Actualiza el Treeview con los datos del inventario (Listar productos)."""
        for item in self.tree.get_children():
            self.tree.delete(item)

        for id_prod, nombre, cantidad, precio in self.inventario.mostrar_todos_los_productos():
            precio_formateado = f"{precio:.2f}"
            self.tree.insert('', tk.END, values=(id_prod, nombre, cantidad, precio_formateado))


if __name__ == "__main__":
    # Bloque de inicio de la aplicación
    root = tk.Tk()
    app = InventarioApp(root)
    root.mainloop()
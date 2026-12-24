import flet as ft
import sqlite3
import re
import unicodedata

from tools.colores import Color
from tools.escaner import Escaner
from tools.rutaBD import obtenerBdPath
from tools.leerBD import leerValorPrecioDolar, leerTablaInventario
from tools.transTuplaAObjeto import transformarDeTuplaAObjetoInventario

class Inventario (ft.Column):
    def __init__ (self, page: ft.Page):
        super().__init__()

        self.listaColores = Color().colorSwitch

        self.BdPath = obtenerBdPath()
        
        self.precioDolarGuardado = leerValorPrecioDolar(self.BdPath)
        self.precioDolar = self.precioDolarGuardado if self.precioDolarGuardado is not None else 500
        self.precioDolarProducto = 0
        
        self.listaProductos = []
        self.cargarListaProductos()

        self.lector = Escaner(page)
        self.codigoBarras = ""

        self.productoSeleccionado = {}
        """
        Objeto de ejemplo:
        {
            "id",
            "nombre": "Harina PAN",
            "tipo": "Comida",
            "cantidad": 20,
            "precio": 200,
            "excento": True,
            "nombre_buscar": "harina pan"
        }
        """

        self.switchTipos = {
            0: {
                "nombre": "Chuchería",
                "porcen_ganancia": 50,
                "excento": False
            },
            1: {
                "nombre": "Útiles Escolares",
                "porcen_ganancia": 50,
                "excento": False
            },
            2: {
                "nombre": "Víveres",
                "porcen_ganancia": 30,
                "excento": True
            },
            3: {
                "nombre": "Limpieza",
                "porcen_ganancia": 30,
                "excento": False
            },
            4: {
                "nombre": "Limpieza Ex.",
                "porcen_ganancia": 30,
                "excento": True
            },
            5: {
                "nombre": "Charcutería",
                "porcen_ganancia": 40,
                "excento": False
            },
            6: {
                "nombre": "Bebidas",
                "porcen_ganancia": 30,
                "excento": False
            },
            7: {
                "nombre": "Helado",
                "porcen_ganancia": 40,
                "excento": False
            },
            8: {
                "nombre": "Maní y Condimentos",
                "porcen_ganancia": 50,
                "excento": False
            },
            9: {
                "nombre": "Medicina",
                "porcen_ganancia": 30,
                "excento": True
            },
            10: {
                "nombre": "Bisutería y Juguetes",
                "porcen_ganancia": 50,
                "excento": False
            },
        }

        #controles para el popupAgregar
        self.campoNombreProducto = ft.TextField(
            label="Nombre del producto",
            expand=True,
            hint_text="Ingrese nombre del producto"
        )
        self.textoCodigoBarras = ft.Text("Código: Sin Escanear")
        self.menuTipoProductos = ft.Dropdown(
            enable_filter=True,
            editable=True,
            menu_height=250,
            label="Tipo de producto",
            options=[
                ft.DropdownOption(key=tipo["nombre"], text=tipo["nombre"])
                for tipo in self.switchTipos.values()
            ],
            on_select=self.actualizarPrecioSugerido
        )
        self.campoPrecioPaquete = ft.TextField(
            label="Precio del paquete",
            expand=True,
            hint_text="Ingrese precio del paquete",
            on_change=self.actualizarPrecioSugerido
        )
        self.campoCantidadPaquete = ft.TextField(
            label="Cantidad de productos",
            expand=True,
            hint_text="Ingrese cantidad de productos",
            on_change=self.actualizarPrecioSugerido
        )
        self.textoPrecioSugerido = ft.Text("Precio sugerido: -- Bs.")
        self.campoPrecio = ft.TextField(
            label="Precio",
            expand=True,
            hint_text="Ingrese precio",
            on_change=self.actualizarPrecioDolarProducto
        )
        self.textoPrecioDolar = ft.Text("Precio en dólares: -- $")

        #controles para popupModificar
        self.campoNuevoPrecioPaquete = ft.TextField(
            label="Precio del paquete",
            expand=True, 
            hint_text="Ingrese precio del paquete",
            on_change=self.actualizarNuevoPrecioSugerido
        )
        self.campoNuevoCantidadPaquete = ft.TextField(
            label="Cantidad de productos",
            expand=True,
            hint_text="Ingrese cantidad de productos",
            on_change=self.actualizarNuevoPrecioSugerido
        )
        self.textoNuevoPrecioSugerido = ft.Text("Precio sugerido: -- Bs.")
        self.campoNuevoPrecio = ft.TextField(
            label="Nuevo precio",
            expand=True,
            hint_text="Ingrese nuevo precio",
            on_change=self.actualizarNuevoPrecioDolar
        )
        self.textoNuevoPrecioDolar = ft.Text("Precio en dólares: -- $")

        #control para el campo de búsqueda
        self.campoBuscar = ft.TextField(hint_text="Ingrese nombre", border=ft.NoInputBorder(), expand=True)

        '''
        self.listaProductos = [
            {
                "nombre": "Harina PAN",
                "tipo": "Comida",
                "cantidad": 20,
                "precio_usd": 2,
                "precio_bs": 560
            },
            {
                "nombre": "Harina PAN",
                "tipo": "Comida",
                "cantidad": 20,
                "precio_usd": 2,
                "precio_bs": 560
            },
            {
                "nombre": "Harina PAN",
                "tipo": "Comida",
                "cantidad": 20,
                "precio_usd": 2,
                "precio_bs": 560
            },
            {
                "nombre": "Leche Condensada Deslactozada",
                "tipo": "Comida",
                "cantidad": 20,
                "precio_usd": 2,
                "precio_bs": 560
            },
            {
                "nombre": "Lorem ipsum dolor sit amet, consectetur adipiscing elit. Duis gravida nibh ut odio cursus tincidunt. Mauris eu fermentum enim. Quisque eu metus odio. Nullam pretium congue dui, ut fermentum sapien tincidunt nec. Ut tortor tellus, rhoncus vitae augue a, vehicula tempus metus. Sed tincidunt mattis dignissim. Aenean fringilla, leo tristique volutpat faucibus, mauris purus efficitur ante, vel laoreet ex felis et nulla. Cras a enim eget arcu lobortis venenatis. Integer lobortis dictum feugiat. Mauris nec ipsum enim. Aliquam maximus dolor porttitor eros posuere ultrices. Vestibulum nec felis vitae odio semper congue eget id felis. In vel augue vitae turpis vulputate fringilla ut sed tellus.",
                "tipo": "Comida",
                "cantidad": 20,
                "precio_usd": 2,
                "precio_bs": 560
            },
            {
                "nombre": "Harina PAN",
                "tipo": "Comida",
                "cantidad": 20,
                "precio_usd": 2,
                "precio_bs": 560
            },
            {
                "nombre": "Harina PAN",
                "tipo": "Comida",
                "cantidad": 20,
                "precio_usd": 2,
                "precio_bs": 560
            },
            {
                "nombre": "Queso Mascarpone",
                "tipo": "Comida",
                "cantidad": 20,
                "precio_usd": 2,
                "precio_bs": 560
            },
        ]
        '''

        #para que la vista pueda ser scrolleable
        self.scroll=ft.ScrollMode.ALWAYS

        #para que el ResponsiveRow pueda mostrarse en todos los dispositivos
        self.expand=True

        #recuadro para ingresar un nuevo producto
        self.popupAgregar = ft.AlertDialog(
            modal=True,
            scrollable=True,
            title=ft.Text("Añadir"),
            content=ft.Column(
                scroll=ft.ScrollMode.ALWAYS,
                controls=[
                    self.campoNombreProducto,
                    ft.Button(
                        content="Escanear código de barras",
                        style=ft.ButtonStyle(self.listaColores["amarillo"]),
                        bgcolor=self.listaColores["azul"],
                        on_click=lambda e: page.run_task(self.lector.abrirLector, self.recibirCodigo) if (page.window.width or 0) < 600 else None
                    ),
                    self.textoCodigoBarras,
                    self.menuTipoProductos,
                    self.campoPrecioPaquete,
                    self.campoCantidadPaquete,
                    self.textoPrecioSugerido,
                    self.campoPrecio,
                    self.textoPrecioDolar
                ]
            ),
            actions_alignment=ft.MainAxisAlignment.CENTER,
            actions=[
                ft.TextButton("Añadir", on_click=lambda e: self.aniadirProducto(page)),
                ft.TextButton("Cancelar", on_click=lambda e: page.pop_dialog())
            ]
        )

        #recuadro para modificar producto
        self.popupModificar = ft.AlertDialog(
            modal=True,
            scrollable=True,
            title=ft.Text(""),
            content=ft.Column([
                self.campoNuevoPrecioPaquete,
                self.campoNuevoCantidadPaquete,
                self.textoNuevoPrecioSugerido,
                self.campoNuevoPrecio,
                self.textoNuevoPrecioDolar
            ]),
            actions_alignment=ft.MainAxisAlignment.END,
            actions=[
                ft.TextButton("Actualizar", on_click=lambda e: self.modificarProducto(page)),
                ft.TextButton("Cancelar", on_click=lambda e: page.pop_dialog()),
            ]
        )

        #recuadro para eliminar producto
        self.popupEliminar = ft.AlertDialog(
            modal=True,
            scrollable=True,
            title=ft.Text("Eliminar"),
            content=ft.Text(""),
            actions_alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
            actions=[
                ft.TextButton("Cancelar", on_click=lambda e: page.pop_dialog()),
                ft.TextButton("Eliminar", on_click=lambda e: self.eliminarProducto(page))
            ]
        )

        #fila de productos para Android
        self.filaProductos = ft.Column(
            alignment=ft.MainAxisAlignment.CENTER,
            controls=[
                self.crearContenedor(page=page, objeto=producto)
                for producto in self.listaProductos
            ]
        )

        #tabla de productos para Windows
        self.tablaProductos = ft.DataTable(
            bgcolor=self.listaColores["gris"],
            border=ft.Border.all(width=2, color=self.listaColores["azul"]),
            expand=True,
            border_radius=10,
            horizontal_lines=ft.border.BorderSide(width=1, color=self.listaColores["azul"]),
            vertical_lines=ft.BorderSide(width=1, color=self.listaColores["azul"]),
            columns=[
                ft.DataColumn(ft.Text(value="Nombre", color=self.listaColores["azul"])),
                ft.DataColumn(ft.Text(value="Tipo", color=self.listaColores["azul"])),
                ft.DataColumn(ft.Text(value="Cantidad", color=self.listaColores["azul"])),
                ft.DataColumn(ft.Text(value="Precio $", color=self.listaColores["azul"])),
                ft.DataColumn(ft.Text(value="Precio Bs.", color=self.listaColores["azul"])),
                ft.DataColumn(ft.Text(value="Modificar", color=self.listaColores["azul"]))
            ],
            rows=[
                self.crearFila(page=page, objeto=producto)
                for producto in self.listaProductos
            ],
            data_row_min_height=30,
            data_row_max_height=float("inf")
        )

        self.controls = [
            ft.Row(controls=[]),
            ft.Row(
                alignment=ft.MainAxisAlignment.CENTER,
                vertical_alignment=ft.CrossAxisAlignment.CENTER,
                controls=[
                    #para generar una barra de búsqueda con tamaño responsivo
                    self.crearBarraBusqueda(page=page,tamagno=200) if (page.window.width or 0) < 600 else self.crearBarraBusqueda(page=page,tamagno=800)
                ]
            ),
            ft.Row(
                adaptive=True,
                alignment=ft.MainAxisAlignment.CENTER,
                vertical_alignment=ft.CrossAxisAlignment.CENTER,
                controls=[
                    #define el contenido dependiendo del dispositivo
                    self.tablaProductos if (page.window.width or 0) >= 600 else self.filaProductos
                ]
            )
        ]

    #generador de contenedores para la vista de Android
    def crearContenedor (self, page, objeto):
        nombre = objeto["nombre"]
        tipo = objeto["tipo"]
        cantidad = objeto["cantidad"]
        precio = int(objeto["precio"])
        precioUsd = precio / 100
        precioBs = round((precio * self.precioDolar) /100)

        return ft.Container(
            bgcolor=self.listaColores["gris"],
            width=300,
            padding=10,
            border_radius=15,
            content=ft.Column(
                alignment=ft.MainAxisAlignment.CENTER,
                controls=[
                    ft.Text(nombre, size=16, color=self.listaColores["azul"], weight=ft.FontWeight.BOLD),
                    ft.Row([
                        ft.Column([
                            ft.Text(tipo, size=12, color=self.listaColores["negro"]),
                            ft.Row([
                                ft.Text("PRECIO:", weight=ft.FontWeight.BOLD),
                                ft.Column([
                                    ft.Text(f"{precioUsd} $"),
                                    ft.Text(f"{precioBs} Bs.")
                                ])
                            ]),
                        ]),
                        ft.Column([
                            ft.Row([
                                ft.Text("CANTIDAD:", weight=ft.FontWeight.BOLD),
                                ft.Text(f"{cantidad}")
                            ]),
                            ft.Column([
                                self.crearBotonModificar(page=page, objeto=objeto),
                                self.crearBotonEliminar(page=page, objeto=objeto)
                            ])
                        ]),
                    ]),
                ]
            )
        )

    #generador fila para la tabla de la vista de Windows
    def crearFila (self, page, objeto):
        nombre = objeto["nombre"]
        tipo = objeto["tipo"]
        cantidad = objeto["cantidad"]
        precioUsd = int(objeto["precio"]) / 100
        precioBs = precioUsd * self.precioDolar

        return ft.DataRow([
            ft.DataCell(ft.Text(
                value=nombre,
                color=self.listaColores["azul"]
            )),
            ft.DataCell(ft.Text(
                value=tipo,
                color=self.listaColores["amarillo"]
            )),
            ft.DataCell(ft.Text(f"{cantidad}")),
            ft.DataCell(ft.Text(f"{precioUsd} $")),
            ft.DataCell(ft.Text(f"{precioBs} Bs.")),
            ft.DataCell(ft.Column(
                height=90,
                alignment=ft.MainAxisAlignment.CENTER,
                controls=[
                    self.crearBotonModificar(page=page, objeto=objeto),
                    self.crearBotonEliminar(page=page, objeto=objeto)
                ]
            ))
        ])

    #generador barra de búsqueda responsiva
    def crearBarraBusqueda (self, page, tamagno):
        return ft.Row(
            controls=[
                ft.Container(
                    padding=10,
                    width=tamagno,
                    bgcolor=self.listaColores["amarillo"],
                    border_radius=15,
                    content=ft.Row([
                        ft.Icon(ft.Icons.SEARCH, color=self.listaColores["gris"]),
                        self.campoBuscar,
                        ft.Button(content="Buscar", bgcolor=self.listaColores["amarillo"], color=self.listaColores["azul"], on_click=lambda e: self.aplicarBusqueda(page))
                    ])
                ),
                ft.FloatingActionButton(icon=ft.Icons.ADD, bgcolor=self.listaColores["amarillo"], on_click=lambda e: page.show_dialog(self.popupAgregar))        
            ]
        )

    #crear botones Modificar y Eliminar
    def crearBotonModificar (self, page, objeto):
        return ft.Button("Modificar", bgcolor=self.listaColores["amarillo"], color=self.listaColores["azul"], on_click=lambda e: self.abrirModificar(page=page, objeto=objeto))

    def crearBotonEliminar (self, page, objeto):
        return ft.Button("Eliminar", bgcolor=ft.Colors.SURFACE_CONTAINER_HIGHEST, color=self.listaColores["azul"], on_click=lambda e: self.abrirEliminar(page=page, objeto=objeto))
    
    #bloque de actualización de los textos en popupAgregar
    def recibirCodigo (self, codigo):
        self.codigoBarras = codigo
        self.textoCodigoBarras.value = f"Código: {codigo}"
        self.textoCodigoBarras.update()

    def obtenerGanancia (self, nombre):
        for tipo in self.switchTipos.values():
            if nombre == tipo["nombre"]:
                return tipo["porcen_ganancia"]

        return 0

    def actualizarPrecioSugerido (self, e = None):
        try:
            precioPaquete = float((self.campoPrecioPaquete.value or "").replace(",", "."))
            cantidadPaquete = float((self.campoCantidadPaquete.value or "").replace(",", "."))
            tipo = self.menuTipoProductos.value

            ganancia = self.obtenerGanancia(tipo)

            precioSugerido = precioPaquete/cantidadPaquete * (1 + ganancia/100)

            self.textoPrecioSugerido.value = f"Precio sugerido: {precioSugerido:.2f} Bs."
        except (ValueError, ZeroDivisionError):
            self.textoPrecioSugerido.value = "Precio sugerido: -- Bs."

        self.textoPrecioSugerido.update()

    def actualizarPrecioDolarProducto (self, e = None):
        try:
            precio = int(self.campoPrecio.value) / self.precioDolar
            self.textoPrecioDolar.value = f"Precio en dólares: {precio:.2f} $"
            self.precioDolarProducto = round(precio * 100)
        except (ValueError, ZeroDivisionError):
            self.textoPrecioDolar.value = "Precio en dólares: -- $"
            self.precioDolarProducto = 0

        self.textoPrecioDolar.update()

    #para determinar si un precio está excento
    def esExcento (self, nombre):
        for tipo in self.switchTipos.values():
            if nombre == tipo["nombre"]:
                return tipo["excento"]

        return False

    #para leer los datos ingresados en pupupAgregar
    def aniadirProducto (self, page):
        id = int(self.codigoBarras)
        precio = self.precioDolarProducto

        try:
            nombre = self.campoNombreProducto.value

            if not nombre:
                raise ValueError

            self.campoNombreProducto.error = None
        except ValueError:
            self.campoNombreProducto.error = "Debe ingresar el nombre del producto"
            self.campoNombreProducto.update()
            return

        try:
            tipo = self.menuTipoProductos.value or ""

            if not tipo:
                raise ValueError
            
            excento = self.esExcento(tipo)
            self.menuTipoProductos.error_text = None
        except ValueError:
            self.menuTipoProductos.error_text = "Debe indicar el tipo de producto"
            self.menuTipoProductos.update()
            return

        try:
            cantidad = int(self.campoCantidadPaquete.value)

            if cantidad <= 0:
                raise ValueError

            self.campoCantidadPaquete.error = None
        except ValueError:
            self.campoCantidadPaquete.error = "Debe ser un número mayor que 0"
            self.campoCantidadPaquete.update()
            return

        self.insertarProductoBaseInventario (id, nombre, tipo, cantidad, precio, excento)
        self.recargarListaProductos(page=page)

        self.codigoBarras = ""
        for campo in (self.campoNombreProducto, self.campoPrecioPaquete, self.campoCantidadPaquete, self.campoPrecio):
            campo.value = ""
        self.textoCodigoBarras.value = "Código: Sin Escanear"
        self.menuTipoProductos.value = None
        self.menuTipoProductos.text = ""
        self.textoPrecioSugerido.value = "Precio sugerido: -- Bs."
        self.textoPrecioDolar.value = "Precio en dólares: -- $"

        page.pop_dialog()
        page.update()

    #para cargar la lista del inventario
    def cargarListaProductos (self):
        lista = leerTablaInventario(self.BdPath) or []
        self.listaProductos = [
            transformarDeTuplaAObjetoInventario(tupla=producto, funcionNormalizar=self.normalizarTexto)
            for producto in lista if producto
        ]

    #para actualizar la lista mostrada
    def recargarListaProductos (self, page):
        self.cargarListaProductos()
        self.aplicarBusqueda(page)

    #bloque para abrir los popup Modificar y Eliminar
    def abrirModificar (self, page, objeto):
        self.productoSeleccionado = objeto

        self.popupModificar.title = ft.Text(f"Modificar: {objeto["nombre"]}")

        for campo in (self.campoNuevoPrecioPaquete, self.campoNuevoCantidadPaquete, self.campoNuevoPrecio):
            campo.value = ""
            campo.error = None

        self.textoNuevoPrecioSugerido.value = "Precio sugerido: -- Bs."
        self.textoNuevoPrecioDolar.value = "Precio en dólares: -- $"

        page.show_dialog(self.popupModificar)

    def abrirEliminar (self, page, objeto):
        self.productoSeleccionado = objeto

        self.popupEliminar.content = ft.Text(f"¿Está usted seguro que desea eliminar {objeto["nombre"]}?")

        page.show_dialog(self.popupEliminar)

    #bloque para actualizar los nuevos precios en popupModificar
    def actualizarNuevoPrecioSugerido (self, e=None):
        try:
            precioPaquete = float((self.campoNuevoPrecioPaquete.value or "").replace(",", "."))
            cantidad = float((self.campoNuevoCantidadPaquete.value or "").replace(",", "."))
            ganancia = self.obtenerGanancia(self.productoSeleccionado["tipo"])

            precioSugerido = precioPaquete/cantidad * (1 + ganancia/100)

            self.textoNuevoPrecioSugerido.value = f"Precio sugerido: {precioSugerido:.2f}"
        except (ValueError, ZeroDivisionError):
            self.textoNuevoPrecioSugerido.value = "Precio sugerido: -- Bs."

        self.textoNuevoPrecioSugerido.update()

    def actualizarNuevoPrecioDolar (self, e=None):
        try:
            precio = int(self.campoNuevoPrecio.value) / self.precioDolar
            self.textoNuevoPrecioDolar.value = f"Precio en dólares: {precio:.2f} $"
            self.precioDolarProducto = round(precio * 100)
        except (ValueError, ZeroDivisionError):
            self.textoNuevoPrecioDolar.value = "Precio en dólares: -- $"
            self.precioDolarProducto = 0

        self.textoNuevoPrecioDolar.update()

    #para normalizar los textos de búsqueda
    def normalizarTexto (self, texto):
        textoNorm = texto.lower()
        textoNorm = unicodedata.normalize("NFKD", textoNorm)
        textoNorm = "".join(char for char in textoNorm if not unicodedata.combining(char))
        patron = r"[^a-z0-9\s]"
        textoNorm = re.sub(patron, "", textoNorm)
        return "".join(textoNorm.split())

    #para desarrollar las búsquedas
    def aplicarBusqueda (self, page):
        textoBuscar = self.campoBuscar.value or ""
        textoBuscar = self.normalizarTexto(textoBuscar)
        coincidencias = self.buscarProductoListaProductos(textoBuscar)

        self.filaProductos.controls = [
            self.crearContenedor(page=page, objeto=producto)
            for producto in coincidencias
        ]
        self.tablaProductos.rows = [
            self.crearFila(page=page, objeto=producto)
            for producto in coincidencias
        ]

        self.update()

    #para leer los datos en el popupModificar
    def modificarProducto (self, page):
        try:
            nuevaCantidad = int(self.campoNuevoCantidadPaquete.value or "")
            
            if nuevaCantidad <= 0:
                raise ValueError

            self.campoNuevoCantidadPaquete.error = None
        except ValueError:
            self.campoNuevoCantidadPaquete.error = "Debe ser un número mayor que 0"
            self.campoNuevoCantidadPaquete.update()
            return

        id = self.productoSeleccionado["id"]
        cantidad = self.productoSeleccionado["cantidad"] + nuevaCantidad
        precio = self.precioDolarProducto

        self.modificarProductoBaseInventario(id, cantidad, precio)
        self.recargarListaProductos(page)

        self.productoSeleccionado = {}
        
        page.pop_dialog()
        page.update()

    #para leer los datos en el popupEliminar
    def eliminarProducto (self, page):
        id = self.productoSeleccionado["id"]

        self.eliminarProductoBaseInventario(id)
        self.recargarListaProductos(page)

        self.productoSeleccionado = {}

        page.pop_dialog()
        page.update()

    #para buscar productos
    def buscarProductoListaProductos (self, nombre):
        listaResultado = [
            producto for producto in self.listaProductos
            if nombre in producto["nombre_buscar"]
        ]

        return listaResultado

    #para insertar nuevo producto en la tabla
    def insertarProductoBaseInventario (self, id: int, nombre: str, tipo: str, cantidad: float, precio: int, excento: bool):
        conn = sqlite3.connect(self.BdPath)

        c = conn.cursor()

        c.execute("""INSERT INTO Inventario (
            'id', 
            'nombre', 
            'tipo', 
            'cantidad', 
            'precio', 
            'excento'
        ) VALUES (?, ?, ?, ?, ?, ?)""", (id, nombre, tipo, cantidad, precio, str(excento)))

        conn.commit()
        conn.close()

    #para modificar productos en la tabla
    def modificarProductoBaseInventario (self, id: int, cantidad: float, precio: int):
        conn = sqlite3.connect(self.BdPath)

        c = conn.cursor()

        c.execute("""UPDATE Inventario 
            SET cantidad = ?, precio = ?
            WHERE id = ?
        """, (cantidad, precio, id))

        conn.commit()
        conn.close()

    #para eliminar productos en la tabla
    def eliminarProductoBaseInventario (self, id: int):
        conn = sqlite3.connect(self.BdPath)

        c = conn.cursor()

        c.execute("DELETE FROM Inventario WHERE id = ?", (id,))

        conn.commit()
        conn.close()
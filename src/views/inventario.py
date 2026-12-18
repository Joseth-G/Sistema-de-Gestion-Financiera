import flet as ft

from tools.colores import Color
from tools.escaner import Escaner

class Inventario (ft.Column):
    def __init__ (self, page: ft.Page):
        super().__init__()

        self.listaColores = Color().colorSwitch

        self.lector = Escaner(page)
        self.codigoBarras = ft.TextField(label="Código de barras")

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
                    ft.TextField(
                        label="Nombre producto",
                        expand=True,
                        hint_text="Ingrese nombre del producto"
                    ),
                    ft.Button(
                        content="Escanear código de barras",
                        style=ft.ButtonStyle(self.listaColores["amarillo"]),
                        bgcolor=self.listaColores["azul"],
                        on_click=lambda e: page.run_task(self.lector.abrirLector, self.recibirCodigo) if (page.window.width or 0) < 600 else None
                    ),
                    self.codigoBarras,
                    ft.Dropdown(
                        enable_filter=True,
                        editable=True,
                        menu_height=250,
                        label="Tipo de producto",
                        options=[
                            ft.DropdownOption(key=self.switchTipos[index]["nombre"], text=self.switchTipos[index]["nombre"])
                            for index in self.switchTipos
                        ]
                    ),
                    ft.TextField(
                        label="Precio paquete",
                        expand=True,
                        hint_text="Ingrese precio del paquete",
                        error="Debe tener 2 decimales"
                    ),
                    ft.TextField(
                        label="Nuevo precio",
                        expand=True,
                        hint_text="Ingrese cantidad de productos"
                    ),
                    ft.Text("Precio sugerido: 1958.33 Bs."),
                    ft.TextField(
                        label="Nuevo precio",
                        expand=True,
                        hint_text="Ingrese nuevo precio",
                        error="Debe ser un número entero"
                    ),
                    ft.Text("Precio dólares: 2 $")
                ]
            ),
            actions_alignment=ft.MainAxisAlignment.CENTER,
            actions=[
                ft.TextButton("Añadir", on_click=lambda e: page.pop_dialog()),
                ft.TextButton("Cancelar", on_click=lambda e: page.pop_dialog())
            ]
        )

        #recuadro para modificar producto
        self.popupModificar = ft.AlertDialog(
            modal=True,
            scrollable=True,
            title=ft.Text("Modificar"),
            content=ft.Column([
                ft.TextField(
                    label="Precio paquete",
                    expand=True,
                    hint_text="Ingrese precio del paquete",
                    error="Debe tenero 2 decimales"
                ),
                ft.TextField(
                    label="Cantidad productos",
                    expand=True,
                    hint_text="Ingrese cantidad de productos"
                ),
                ft.Text("Precio sugerido: 558.33 Bs."),
                ft.TextField(
                    label="Nuevo precio",
                    expand=True,
                    hint_text="Ingrese nuevo precio",
                    error="Debe ser un número entero"
                )
            ]),
            actions_alignment=ft.MainAxisAlignment.END,
            actions=[
                ft.TextButton("Actualizar", on_click=lambda e: page.pop_dialog()),
                ft.TextButton("Cancelar", on_click=lambda e: page.pop_dialog()),
            ]
        )

        #recuadro para eliminar producto
        self.popupEliminar = ft.AlertDialog(
            modal=True,
            scrollable=True,
            title=ft.Text("Eliminar"),
            content=ft.Text("¿Está seguro de que desea eliminar este producto"),
            actions_alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
            actions=[
                ft.TextButton("Cancelar", on_click=lambda e: page.pop_dialog()),
                ft.TextButton("Eliminar", on_click=lambda e: page.pop_dialog()),
            ]
        )

        #botones que se repiten en varias partes del código
        self.botonModificar = ft.Button("Modificar", bgcolor=self.listaColores["amarillo"], color=self.listaColores["azul"], on_click=lambda e: page.show_dialog(self.popupModificar))
        self.botonEliminar = ft.Button("Eliminar", bgcolor=ft.Colors.SURFACE_CONTAINER_HIGHEST, color=self.listaColores["azul"], on_click=lambda e: page.show_dialog(self.popupEliminar))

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
        precioUsd = objeto["precio_usd"]
        precioBs = objeto["precio_bs"]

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
                                ft.Text(f"{precioUsd} $"),
                                ft.Text(f"{precioBs} Bs.")
                            ]),
                        ]),
                        ft.Column([
                            ft.Row([
                                ft.Text("CANTIDAD:", weight=ft.FontWeight.BOLD),
                                ft.Text(f"{cantidad}")
                            ]),
                            ft.Column([
                                self.botonModificar,
                                self.botonEliminar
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
        precioUsd = objeto["precio_usd"]
        precioBs = objeto["precio_bs"]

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
                    self.botonModificar,
                    self.botonEliminar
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
                        ft.TextField(hint_text="Ingrese nombre", border=ft.NoInputBorder(), expand=True),
                        ft.Button(content="Buscar", bgcolor=self.listaColores["amarillo"], color=self.listaColores["azul"])
                    ])
                ),
                ft.FloatingActionButton(icon=ft.Icons.ADD, bgcolor=self.listaColores["amarillo"], on_click=lambda e: page.show_dialog(self.popupAgregar))        
            ]
        )

    def recibirCodigo (self, codigo):
        self.codigoBarras.value = codigo
        self.codigoBarras.update()
import flet as ft

from tools.colores import Color

class Inventario (ft.Column):
    def __init__ (self, page: ft.Page):
        super().__init__()

        self.listaColores = Color().colorSwitch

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

        #para que la vista pueda ser scrolleable
        self.scroll=ft.ScrollMode.ALWAYS

        #para que el ResponsiveRow pueda mostrarse en todos los dispositivos
        self.expand=True

        #para generar una barra de búsqueda con tamaño responsivo
        self.barraBusqueda = self.crearBarraBusqueda(tamagno=300) if (page.window.width or 0) < 600 else self.crearBarraBusqueda(800)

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
            border=ft.border.all(width=2, color=self.listaColores["azul"]),
            expand=True,
            border_radius=10,
            horizontal_lines=ft.border.BorderSide(width=1, color=self.listaColores["azul"]),
            columns=[
                ft.DataColumn(ft.Text(value="Nombre", color=self.listaColores["azul"])),
                ft.DataColumn(ft.Text(value="Tipo", color=self.listaColores["azul"])),
                ft.DataColumn(ft.Text(value="Cantidad", color=self.listaColores["azul"])),
                ft.DataColumn(ft.Text(value="Precio $", color=self.listaColores["azul"])),
                ft.DataColumn(ft.Text(value="Precio Bs.", color=self.listaColores["azul"])),
            ],
            rows=[
                self.crearFila(objeto=producto)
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
                    self.barraBusqueda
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
            width=350,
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
                            ft.Row([
                                ft.Button(
                                    "Modificar",
                                    bgcolor=self.listaColores["amarillo"],
                                    color=self.listaColores["azul"]
                                ),
                                ft.Button(
                                    "Eliminar",
                                    bgcolor=ft.Colors.SURFACE_CONTAINER_HIGHEST,
                                    color=self.listaColores["azul"]
                                )
                            ])
                        ]),
                    ]),
                ]
            )
        )

    #generador fila para la tabla de la vista de Windows
    def crearFila (self, objeto):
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
            ft.DataCell(ft.Text(f"{precioBs} Bs."))
        ])

    #generador barra de búsqueda responsiva
    def crearBarraBusqueda (self, tamagno):
        return ft.Row(
            spacing=12,
            run_spacing=12,
            controls=[
                ft.Container(
                    col=11,
                    padding=10,
                    width=tamagno,
                    bgcolor=self.listaColores["amarillo"],
                    border_radius=15,
                    content=ft.Row([
                        ft.Icon(ft.Icons.SEARCH, color=self.listaColores["gris"]),
                        ft.TextField(hint_text="Ingrese nombre", border_width=0, expand=True),
                        ft.Button(text="Buscar", bgcolor=self.listaColores["amarillo"], color=self.listaColores["azul"])
                    ])
                ),
                ft.FloatingActionButton(icon=ft.Icons.ADD, bgcolor=self.listaColores["amarillo"], col=1)
                
            ]
        )
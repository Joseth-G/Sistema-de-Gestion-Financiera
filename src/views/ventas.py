import flet as ft

from tools.colores import Color
from tools.escaner import Escaner

class Ventas (ft.Column):
    def __init__ (self, page: ft.Page):
        super().__init__()

        self.listaColores = Color().colorSwitch

        self.lector = Escaner(page)
        self.codigoBarras = ft.TextField(label="Código de barras")

        self.listaVentas = [
            {
                "fecha": "15/12/2026",
                "ID": 1,
                "lista_productos": [
                    {
                        "nombre": "Queso",
                        "cantidad": 2,
                        "precio": 2000
                    },
                    {
                        "nombre": "Huevos",
                        "cantidad": 15,
                        "precio": 1000
                    },
                    {
                        "nombre": "Pepito",
                        "cantidad": 3,
                        "precio": 600
                    }
                ],
                "monto": 3600,
                "imponible": 600,
                "IVA": 36
            },
            {
                "fecha": "15/12/2026",
                "ID": 1,
                "lista_productos": [
                    {
                        "nombre": "Queso",
                        "cantidad": 2,
                        "precio": 2000
                    },
                    {
                        "nombre": "Huevos",
                        "cantidad": 15,
                        "precio": 1000
                    },
                    {
                        "nombre": "Pepito",
                        "cantidad": 3,
                        "precio": 600
                    }
                ],
                "monto": 3600,
                "imponible": 600,
                "IVA": 36
            },
            {
                "fecha": "15/12/2026",
                "ID": 1,
                "lista_productos": [
                    {
                        "nombre": "Queso",
                        "cantidad": 2,
                        "precio": 2000
                    },
                    {
                        "nombre": "Huevos",
                        "cantidad": 15,
                        "precio": 1000
                    },
                    {
                        "nombre": "Pepito",
                        "cantidad": 3,
                        "precio": 600
                    }
                ],
                "monto": 3600,
                "imponible": 600,
                "IVA": 36
            },
            {
                "fecha": "15/12/2026",
                "ID": 1,
                "lista_productos": [
                    {
                        "nombre": "Queso",
                        "cantidad": 2,
                        "precio": 2000
                    },
                    {
                        "nombre": "Huevos",
                        "cantidad": 15,
                        "precio": 1000
                    },
                    {
                        "nombre": "Pepito",
                        "cantidad": 3,
                        "precio": 600
                    }
                ],
                "monto": 3600,
                "imponible": 600,
                "IVA": 36
            },
            {
                "fecha": "15/12/2026",
                "ID": 1,
                "lista_productos": [
                    {
                        "nombre": "Queso",
                        "cantidad": 2,
                        "precio": 2000
                    },
                    {
                        "nombre": "Huevos",
                        "cantidad": 15,
                        "precio": 1000
                    },
                    {
                        "nombre": "Pepito",
                        "cantidad": 3,
                        "precio": 600
                    }
                ],
                "monto": 3600,
                "imponible": 600,
                "IVA": 36
            },
            {
                "fecha": "15/12/2026",
                "ID": 1,
                "lista_productos": [
                    {
                        "nombre": "Queso",
                        "cantidad": 2,
                        "precio": 2000
                    },
                    {
                        "nombre": "Huevos",
                        "cantidad": 15,
                        "precio": 1000
                    },
                    {
                        "nombre": "Pepito",
                        "cantidad": 3,
                        "precio": 600
                    }
                ],
                "monto": 3600,
                "imponible": 600,
                "IVA": 36
            }
        ]

        self.venta = [
            {
                "nombre": "Queso",
                "cantidad": 2,
                "precio": 2000
            },
            {
                "nombre": "Huevos",
                "cantidad": 15,
                "precio": 1000
            },
            {
                "nombre": "Pepito",
                "cantidad": 3,
                "precio": 600
            }
        ]

        #para que la vista pueda ser scrolleable
        self.scroll=ft.ScrollMode.ALWAYS

        #para que el ResponsiveRow pueda mostrarse en todos los dispositivos
        self.expand=True

        #recuadro para ingresar nueva venta
        self.popupAgregar = ft.AlertDialog(
            modal=True,
            scrollable=True,
            title=ft.Text("Nueva Venta"),
            content=ft.Column(
                scroll=ft.ScrollMode.ALWAYS,
                controls=[
                    ft.Button(
                        content="Escanear código de barras",
                        color=self.listaColores["amarillo"],
                        bgcolor=self.listaColores["azul"],
                        on_click=lambda e: page.run_task(self.lector.abrirLector, self.recibirCodigo) if (page.window.width or 0) < 600 else None
                    ),
                    self.codigoBarras,
                    ft.TextField(
                        label="Cantidad",
                        expand=True,
                        hint_text="Ingrese cantidad de producto"
                    ),
                    ft.Button(
                        content="Ingresar producto",
                        color=self.listaColores["azul"],
                        bgcolor=self.listaColores["gris"]
                    ),
                    ft.Divider(
                        thickness=2,
                        color=self.listaColores["azul"]
                    ),
                    ft.Column([
                        ft.Row([
                            ft.Text(f"{producto["cantidad"]}"),
                            ft.Text(producto["nombre"]),
                            ft.Text(f"{producto["precio"]}")
                        ]) for producto in self.venta
                    ]),
                    ft.Text("Total: 3600 Bs. 3.6 $"),
                    ft.Divider(
                        thickness=2,
                        color=self.listaColores["azul"]
                    ),
                    ft.Text("¿Es Deuda?"),
                    ft.RadioGroup(ft.Row([
                        ft.Radio(value="si", label="Sí"),
                        ft.Radio(value="no", label="No")
                    ])),
                    ft.TextField(
                        label="Nombre",
                        expand=True,
                        hint_text="Ingrese nombre del deudor"
                    ),
                    ft.Divider(
                        thickness=2,
                        color=self.listaColores["azul"]
                    ),
                    ft.Text("Pago", weight=ft.FontWeight.BOLD, color=self.listaColores["amarillo"]),
                    ft.TextField(
                        label="Bolívares (Punto, PM)",
                        expand=True,
                        hint_text="Ingrese pago en Bs."
                    ),
                    ft.Text("Falta: 1600 Bs. 1.6 $"),
                    ft.TextField(
                        label="Dólares",
                        expand=True,
                        hint_text="Ingrese pago en $"
                    ),
                    ft.Text("Falta: 1600 Bs. 1.6 $"),
                    ft.TextField(
                        label="Bolívares (Efectivo)",
                        expand=True,
                        hint_text="Ingrese pago en Bs."
                    ),
                    ft.Text("Falta: 1600 Bs. 1.6 $")
                ]
            ),
            actions_alignment=ft.MainAxisAlignment.CENTER,
            actions=[
                ft.TextButton("Añadir", on_click=lambda e: page.pop_dialog()),
                ft.TextButton("Cancelar", on_click=lambda e: page.pop_dialog())
            ]
        )

        #fila de ventas para Android
        self.filaVentas = ft.Column(
            alignment=ft.MainAxisAlignment.CENTER,
            controls=[
                self.crearContenedor(page=page, objeto=venta)
                for venta in self.listaVentas
            ]
        )

        #tabla de ventas para Windows
        self.tablaVentas = ft.DataTable(
            bgcolor=self.listaColores["gris"],
            border=ft.Border.all(width=2, color=self.listaColores["azul"]),
            expand=True,
            border_radius=10,
            horizontal_lines=ft.border.BorderSide(width=1, color=self.listaColores["azul"]),
            columns=[
                ft.DataColumn(ft.Text(value="Fecha", color=self.listaColores["azul"])),
                ft.DataColumn(ft.Text(value="ID", color=self.listaColores["azul"])),
                ft.DataColumn(ft.Text(value="Lista de Productos", color=self.listaColores["azul"])),
                ft.DataColumn(ft.Text(value="Monto", color=self.listaColores["azul"])),
                ft.DataColumn(ft.Text(value="Imponible", color=self.listaColores["azul"])),
                ft.DataColumn(ft.Text(value="IVA", color=self.listaColores["azul"])),
            ],
            rows=[
                self.crearFila(objeto=venta)
                for venta in self.listaVentas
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
                    self.crearBarraBusqueda(page=page, tamagno=200) if (page.window.width or 0) < 600 else self.crearBarraBusqueda(page=page, tamagno=800)
                ]
            ),
            ft.TextButton(
                content="Exportar en Exel: Diciembre de 2026",
                style=ft.ButtonStyle(color=self.listaColores["amarillo"], bgcolor=self.listaColores["azul"])
            ),
            ft.Row(
                adaptive=True,
                alignment=ft.MainAxisAlignment.CENTER,
                vertical_alignment=ft.CrossAxisAlignment.CENTER,
                controls=[
                    #define el contenido dependiendo del dispositivo
                    self.tablaVentas if (page.window.width or 0) >= 600 else self.filaVentas
                ]
            )
        ]
        
    #generador de contenedores para la vista de Android
    def crearContenedor (self, page, objeto):
        fecha = objeto["fecha"]
        id = objeto["ID"]
        monto = objeto["monto"]
        imponible = objeto["imponible"]
        iva = objeto["IVA"]

        return ft.Container(
            bgcolor=self.listaColores["gris"],
            width=300,
            padding=10,
            border_radius=15,
            content=ft.Column(
                alignment=ft.MainAxisAlignment.CENTER,
                controls=[
                    ft.Text(fecha, size=16, color=self.listaColores["azul"], weight=ft.FontWeight.BOLD),
                    ft.Row([
                        ft.Text("ID:", size=12, color=self.listaColores["azul"]),
                        ft.Text(f"{id}", size=12, color=self.listaColores["azul"], weight=ft.FontWeight.BOLD)
                    ]),
                    ft.Row(
                        alignment=ft.MainAxisAlignment.SPACE_EVENLY,
                        controls=[ft.Button("Detalles",bgcolor=self.listaColores["amarillo"],color=self.listaColores["azul"]),
                            ft.Column(
                                    controls=[
                                    ft.Row([
                                        ft.Text("MONTO", weight=ft.FontWeight.BOLD),
                                        ft.Text(f"{monto} Bs.")
                                    ]),
                                    ft.Row([
                                        ft.Text("IMPONIBLE", weight=ft.FontWeight.BOLD),
                                        ft.Text(f"{imponible} Bs.")
                                    ]),
                                    ft.Row([
                                        ft.Text("IVA", weight=ft.FontWeight.BOLD),
                                        ft.Text(f"{iva} Bs.")
                                    ])
                                ]
                            )
                        ]
                    )
                ]
            )
        )

    #generador fila para la tabla de la vista de Windows
    def crearFila (self, objeto):
        fecha = objeto["fecha"]
        id = objeto["ID"]
        listaProductos = objeto["lista_productos"]
        monto = objeto["monto"]
        imponible = objeto["imponible"]
        iva = objeto["IVA"]

        return ft.DataRow([
            ft.DataCell(ft.Text(
                value=f"{fecha}",
                color=self.listaColores["azul"]
            )),
            ft.DataCell(ft.Text(
                value=f"{id}",
                color=self.listaColores["amarillo"]
            )),
            ft.DataCell(ft.Column(
                controls=[
                    self.crearLista(producto)
                    for producto in listaProductos
                ]
            )),
            ft.DataCell(ft.Text(f"{monto} Bs.")),
            ft.DataCell(ft.Text(f"{imponible} Bs.")),
            ft.DataCell(ft.Text(f"{iva} Bs."))
        ])

    #generador lista de productos
    def crearLista (self, producto):
        cantidad = producto["cantidad"]
        nombre = producto["nombre"]
        precio = producto["precio"]

        return ft.Row([
            ft.Text(f"{cantidad}"),
            ft.Text(nombre),
            ft.Text(f"{precio}")
        ])

    #generador barra de búsqueda responsiva
    def crearBarraBusqueda (self, page, tamagno):
        return ft.Row(
            spacing=12,
            run_spacing=12,
            controls=[
                ft.Container(
                    padding=10,
                    width=tamagno,
                    bgcolor=self.listaColores["amarillo"],
                    border_radius=15,
                    content=ft.Row([
                        ft.Icon(ft.Icons.SEARCH, color=self.listaColores["gris"]),
                        ft.TextField(hint_text="Ingrese fecha", border=ft.NoInputBorder(), expand=True),
                        ft.Button(content="Buscar",bgcolor=self.listaColores["amarillo"], color=self.listaColores["azul"])
                    ])
                ),
                ft.FloatingActionButton(icon=ft.Icons.ADD, bgcolor=self.listaColores["amarillo"], on_click=lambda e: page.show_dialog(self.popupAgregar))
            ]
        )

    def recibirCodigo (self, codigo):
        self.codigoBarras.value = codigo
        self.codigoBarras.update()
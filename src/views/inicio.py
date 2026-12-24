import flet as ft
import sqlite3

from tools.colores import Color
from tools.rutaBD import obtenerBdPath
from tools.leerBD import leerValorPrecioDolar

class Inicio (ft.Column):
    def __init__ (self, page: ft.Page):
        super().__init__()
        self.listaColores = Color().colorSwitch

        self.BdPath = obtenerBdPath()

        self.crearBaseDolar()
        self.crearBaseInventario()

        self.precioDolarGuardado = leerValorPrecioDolar(self.BdPath)
        self.precioDolar = self.precioDolarGuardado if self.precioDolarGuardado is not None else 500

        self.contenidoPrecio = ft.Text(value=f"Precio Dólar: {self.precioDolar} Bs.", color=self.listaColores["negro"], weight=ft.FontWeight.BOLD)
        
        self.campoNuevoPrecio = ft.TextField(
            label="Nuevo Precio",
            hint_text="Ingrese nuevo precio",
            keyboard_type=ft.KeyboardType.NUMBER,
            autofocus=True,
            input_filter=ft.NumbersOnlyInputFilter(),
            on_submit=lambda e: self.actualizarPrecio(page)
        )

        #recuadro para modificar precio del dólar
        self.popupCambiar = ft.AlertDialog(
            modal=True,
            scrollable=True,
            title=ft.Text("Actualizar Precio"),
            content=self.campoNuevoPrecio,
            actions_alignment=ft.MainAxisAlignment.END,
            actions=[
                ft.TextButton("Actualizar", on_click=lambda e: self.actualizarPrecio(page)),
                ft.TextButton("Cancelar", on_click=lambda e: self.cancelarActualizarPrecio(page))
            ]
        )

        self.listaGrid = [
            #precio 
            {
                "max": 12,
                "fondo": self.listaColores["amarillo"],
                "contenido": ft.Row(
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                    controls=[
                        self.contenidoPrecio,
                        ft.Button(content="Actualizar", on_click=lambda e: page.show_dialog(self.popupCambiar))
                    ]
                )
            },
            #ganancia
            {
                "max": 6,
                "fondo": self.listaColores["gris"],
                "contenido": ft.Column([
                    ft.Text("GANANCIA DEL MES", size=16, color=self.listaColores["negro"]),
                    ft.Text("$ 1 chillón", size=30, color=self.listaColores["azul"], text_align=ft.TextAlign.CENTER, weight=ft.FontWeight.BOLD)
                ])
            },
            #pérdida
            {
                "max": 6,
                "fondo": self.listaColores["gris"],
                "contenido": ft.Column([
                    ft.Text("PERDIDAS DEL MES", size=16, color=self.listaColores["negro"]),
                    ft.Text("$ -1", size=30, color=self.listaColores["azul"], text_align=ft.TextAlign.CENTER, weight=ft.FontWeight.BOLD)
                ])
            },
            #deuda 
            {
                "max": 12,
                "fondo": self.listaColores["azul"],
                "contenido": ft.Row(
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                    controls=[
                        ft.Text("Próxima Deuda:", color=self.listaColores["amarillo"], weight=ft.FontWeight.BOLD),
                        ft.Text("07/01 $13.40", color=self.listaColores["amarillo"])
                    ]
                )
            }
        ]

        #para que la vista pueda ser scrolleable
        self.scroll=ft.ScrollMode.ALWAYS

        #para que el ResponsiveRow pueda mostrarse en todos los dispositivos
        self.expand=True

        self.controls = [
            ft.ResponsiveRow(
                spacing=12,
                run_spacing=12,
                controls=[
                    self.generarContenedores(max=grid["max"], colorFondo=grid["fondo"], contenido=grid["contenido"])
                    for grid in self.listaGrid
                ]
            )
        ]

    def generarContenedores (self, max, colorFondo, contenido):
        return ft.Container(
            col={"xs": 12, "md":max},
            padding=16,
            bgcolor=colorFondo,
            border_radius=8,
            content=contenido
        )

    #funciones para actualizar los precios
    def actualizarPrecio (self, page):
        texto = (self.campoNuevoPrecio.value or "").strip()

        if not (texto.isascii() and texto.isdigit()) or int(texto) <= 0:
            self.campoNuevoPrecio.error = "Ingrese un número entero mayor que 0"
            self.campoNuevoPrecio.update()
            return

        self.precioDolar = int(texto)
        self.contenidoPrecio.value = f"Precio Dólar: {self.precioDolar} Bs."
        self.contenidoPrecio.update()

        self.insertarValorBaseDolar(valor=self.precioDolar)
        
        self.campoNuevoPrecio.value = ""
        self.campoNuevoPrecio.error = None
        page.pop_dialog()

    def cancelarActualizarPrecio (self, page):
        self.campoNuevoPrecio.value = ""
        self.campoNuevoPrecio.error = None
        page.pop_dialog()

    #función para crear la base de datos de dólares
    def crearBaseDolar (self):
        conn = sqlite3.connect(self.BdPath)
        
        c = conn.cursor()

        c.execute("CREATE TABLE IF NOT EXISTS Dolar(valor INTEGER)")
        
        conn.commit()
        conn.close()

    #función para insertar nuevo valor del dólar
    def insertarValorBaseDolar (self, valor: int):
        conn = sqlite3.connect(self.BdPath)

        c = conn.cursor()

        c.execute("INSERT INTO Dolar ('valor') VALUES (?)", (valor,))

        conn.commit()
        conn.close()
    
    #función para crear la base de datos de inventario
    def crearBaseInventario (self):
        conn = sqlite3.connect(self.BdPath)

        c = conn.cursor()

        c.execute("""CREATE TABLE IF NOT EXISTS Inventario(
            id INTEGER,
            nombre TEXT,
            tipo TEXT,
            cantidad INTEGER,
            precio INTEGER,
            excento TEXT
        )""")

        conn.commit()
        conn.close()
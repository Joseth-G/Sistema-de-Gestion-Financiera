import flet as ft

from tools.colores import Color

class Inicio (ft.Column):
    def __init__ (self, page: ft.Page):
        super().__init__()
        self.listaColores = Color().colorSwitch

        #recuadro para modificar precio del dólar
        self.popupCambiar = ft.AlertDialog(
            modal=True,
            scrollable=True,
            title=ft.Text("Actualizar Precio"),
            content=ft.TextField(
                label="Nuevo Precio",
                hint_text="Ingrese nuevo precio"
            ),
            actions_alignment=ft.MainAxisAlignment.END,
            actions=[
                ft.TextButton("Actualizar", on_click=lambda e: page.close(self.popupCambiar)),
                ft.TextButton("Cancelar", on_click=lambda e: page.close(self.popupCambiar))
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
                        ft.Text("Precio Dólar: 1000Bs.",color=self.listaColores["negro"], weight=ft.FontWeight.BOLD),
                        ft.ElevatedButton("Actualizar", on_click=lambda e: page.open(self.popupCambiar))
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
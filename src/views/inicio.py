import flet as ft

from tools.colores import Color

class Inicio (ft.Column):
    def __init__ (self, page: ft.Page):
        super().__init__()
        self.listaColores = Color().colorSwitch

        self.ganancia = ft.Container(
            padding=20,
            border_radius=15,
            bgcolor=self.listaColores["amarillo"],
            width=300,
            height=150,
            content=ft.Column([
                ft.Text("GANANCIA DEL MES", size=16, color=self.listaColores["azul"]),
                ft.Text("$ 1 chillon", size=30, color=self.listaColores["negro"], text_align=ft.TextAlign.CENTER, weight=ft.FontWeight.BOLD)
            ])
        )

        self.controls = [
            ft.Row(controls=[]),
            ft.Row(
                adaptive=True,
                alignment=ft.MainAxisAlignment.CENTER,
                controls=[
                    self.ganancia
                ]
            )
        ]
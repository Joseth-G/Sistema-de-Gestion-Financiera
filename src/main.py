import flet as ft

#importar herramientas
from tools.colores import Color

def main(page: ft.Page):
    page.title = "FMS"
    page.theme_mode = ft.ThemeMode.LIGHT
    page.scroll = ft.ScrollMode.ALWAYS

    listaColores = Color().colorSwitch

    #switch para sincronizar índices con cada vista de la APP
    switchMenu = {
        0: "/",
        1: "/inventario",
        2: "venta",
    }

    #lista para el nombre y el ícono de cada vista, diseñado para la barra lateral
    botonLista = [
        {
            "nombre": "Inicio",
            "icono": ft.Icons.HOME
        },
        {
            "nombre": "Inventario",
            "icono": ft.Icons.INVENTORY
        },
        {
            "nombre": "Ventas",
            "icono": ft.Icons.ADD_SHOPPING_CART
        }
    ]

    #función para cambiar la vista
    def cambioVista (e):
        index = e.control.selected_index

        page.go(switchMenu[index])

    #función para crear cada botón de navegación
    def crearNavBoton (icono, nombre):
        return ft.NavigationDrawerDestination(
            icon=icono,
            label=nombre,
            selected_icon=icono
        )

    #función para crear la barra frontal de la aplicación
    def crearAppBar ():
        return ft.AppBar(
            title=ft.Text("FMS", color=listaColores["negro"], weight=ft.FontWeight.BOLD),
            center_title=True,
            bgcolor=listaColores["amarillo"]
        )
    

ft.app(main)

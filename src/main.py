import flet as ft

#importar herramientas
from tools.colores import Color

#importar vistas
from views.inicio import Inicio
from views.inventario import Inventario
from views.ventas import Ventas

def main(page: ft.Page):
    page.title = "FMS"
    page.theme_mode = ft.ThemeMode.LIGHT
    page.scroll = ft.ScrollMode.ALWAYS

    listaColores = Color().colorSwitch

    #switch para sincronizar índices con cada vista de la APP
    switchMenu = {
        0: "/",
        1: "/inventario",
        2: "/ventas",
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

        page.navigate(switchMenu[index])

    #función para crear cada botón de la lista de navegación
    def crearNavBoton (icono, nombre):
        return ft.NavigationDrawerDestination(
            icon=icono,
            label=nombre,
            selected_icon=icono
        )

    #función para crear cada botón de la barra de navegación
    def crearBarBoton (icono, nombre):
        return ft.NavigationRailDestination(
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

    #crear lista de navegación
    drawer = ft.NavigationDrawer(
        on_change=cambioVista,
        controls=[
            crearNavBoton(icono=boton["icono"], nombre=boton["nombre"])
            for boton in botonLista
        ]
    )

    #crear barra de navegación
    rail = ft.NavigationRail(
        on_change=cambioVista,
        min_width= 50,
        label_type=ft.NavigationRailLabelType.ALL,
        destinations=[
            crearBarBoton(icono=boton["icono"], nombre=boton["nombre"])
            for boton in botonLista
        ]
    )

    #crear vistas dependiendo del ancho de la ventana
    def generarVistas (ruta, clase):
        if (page.window.width or 0) >= 600:
            return ft.View(
                route=ruta,
                appbar=crearAppBar(),
                controls=[
                    ft.Row(
                        expand=True,
                        vertical_alignment=ft.CrossAxisAlignment.STRETCH,
                        controls=[
                            rail,
                            ft.VerticalDivider(width=1),
                            clase(page)
                        ]
                    )
                ]
            )

        return ft.View(
            route=ruta,
            appbar=crearAppBar(),
            controls=[
                clase(page)
            ],
            drawer=drawer
        )

    def route_change (e=None):
        indice=next((i for i, r in switchMenu.items() if r==page.route), 0)
        rail.selected_index = drawer.selected_index = indice

        page.views.clear()

        if page.route == "/":
            page.views.append(
                generarVistas(ruta="/", clase=Inicio)
            )
        elif page.route == "/inventario":
            page.views.append(
                generarVistas(ruta="/inventario", clase=Inventario)
            )
        elif page.route == "/ventas":
            page.views.append(
                generarVistas(ruta="/ventas", clase=Ventas)
            )
        
        page.update()

    def view_pop (vista):
        page.views.pop()
        top_view = page.views[-1]
        page.navigate(top_view.route)

    page.on_route_change = route_change
    page.on_view_pop = view_pop

    route_change()

ft.run(main)

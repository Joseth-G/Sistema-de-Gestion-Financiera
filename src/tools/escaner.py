import flet as ft

from flet_barcode_scanner import BarcodeScanner, BarcodeFormat, DetectionMode

class Escaner:
    def __init__ (self, page: ft.Page):
        self.lector = BarcodeScanner(
            detection_mode=DetectionMode.ONCE,
            auto_close=True,
            formats=[BarcodeFormat.ALL],
            overlay_title="Apunta al código de barras"
        )
        page.overlay.append(self.lector)

    async def abrirLector(self, deteccion):
        self.lector.on_result = lambda e: deteccion(e.raw_value)
        self.lector.update()
        #para que se espere hasta que se cierre el lector
        try:
            await self.lector.start()
        except TimeoutError:
            pass
def transformarDeTuplaAObjetoInventario (tupla, funcionNormalizar):
    if not tupla:
        return None

    def retornaBooleano (cadena):
        if cadena == "True":
            return True
        else:
            return False
    
    id = tupla[0]
    nombre = tupla[1]
    tipo = tupla[2]
    cantidad = tupla[3]
    precio = tupla[4]
    excento = retornaBooleano(tupla[5])

    return {
        "id": id,
        "nombre": nombre,
        "tipo": tipo,
        "cantidad": cantidad,
        "precio": precio,
        "excento": excento,
        "nombre_buscar": funcionNormalizar(nombre)
    }
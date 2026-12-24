import sqlite3

#función para leer el valor del dólar en la base de datos
def leerValorPrecioDolar (Path):
    conn = sqlite3.connect(Path)

    c = conn.cursor()

    c.execute("SELECT * FROM Dolar ORDER BY rowid DESC LIMIT 1")

    #esto recibe una tupla
    fila = c.fetchone()

    conn.commit()
    conn.close()

    if fila is None:
        return None

    return fila[0]

#función para leer la tabla de datos del inventario en la base de datos
def leerTablaInventario (Path):
    conn = sqlite3.connect(Path)

    c = conn.cursor()

    c.execute("SELECT * FROM Inventario ORDER BY nombre")

    #esto recibe una tabla de tuplas
    lista = c.fetchall()

    conn.commit()
    conn.close()

    if lista is None:
        return None

    return lista
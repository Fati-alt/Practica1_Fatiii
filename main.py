import tkinter as tk
from tkinter import messagebox


def composicion(r1, r2):
    resultado = set()

    for a, b in r1:
        for c, d in r2:

            if b == c:
                resultado.add((a, d))

    return list(resultado)



def potencia_relacion(relacion, n):

    if n < 1:
        return []

    resultado = relacion

    for _ in range(n - 1):
        resultado = composicion(resultado, relacion)

    return resultado


def calcular():

    try:

        conjunto = entrada_conjunto.get().strip()

        if not conjunto:
            raise ValueError("Debe ingresar un conjunto.")

        elementos = [
            elemento.strip()
            for elemento in conjunto.split(",")
        ]

        texto_relacion = txt_relacion.get(
            "1.0",
            tk.END
        ).strip()

        if not texto_relacion:
            raise ValueError(
                "Debe ingresar al menos un par ordenado."
            )

        lineas = texto_relacion.split("\n")

        if len(lineas) > 5:
            raise ValueError(
                "Máximo 5 pares ordenados."
            )

        relacion = []

        for linea in lineas:

            partes = linea.split(",")

            if len(partes) != 2:
                raise ValueError(
                    f"Formato incorrecto: {linea}"
                )

            a = partes[0].strip()
            b = partes[1].strip()

            relacion.append((a, b))

        potencia = int(
            entrada_potencia.get()
        )

        resultado = potencia_relacion(
            relacion,
            potencia
        )

        texto_resultado = ""

        texto_resultado += (
            f"Conjunto: {set(elementos)}\n\n"
        )

        texto_resultado += (
            f"Relación R:\n{relacion}\n\n"
        )

        texto_resultado += (
            f"R^{potencia}:\n{resultado}"
        )

        lbl_resultado.config(
            text=texto_resultado
        )

    except Exception as e:

        messagebox.showerror(
            "Error",
            str(e)
        )



ventana = tk.Tk()

ventana.title(
    "Potencias de Relaciones"
)

ventana.geometry("700x600")


titulo = tk.Label(
    ventana,
    text="Calculadora de Potencias de Relaciones",
    font=("Arial", 16, "bold")
)

titulo.pack(pady=10)

lbl_conjunto = tk.Label(
    ventana,
    text="Conjunto (separado por comas):"
)

lbl_conjunto.pack()

entrada_conjunto = tk.Entry(
    ventana,
    width=50
)

entrada_conjunto.pack(pady=5)

lbl_relacion = tk.Label(
    ventana,
    text="Pares ordenados (uno por línea, formato: a,b)"
)

lbl_relacion.pack()

txt_relacion = tk.Text(
    ventana,
    width=40,
    height=8
)

txt_relacion.pack(pady=5)


lbl_potencia = tk.Label(
    ventana,
    text="Potencia:"
)

lbl_potencia.pack()

entrada_potencia = tk.Entry(
    ventana,
    width=10
)

entrada_potencia.pack(pady=5)


btn_calcular = tk.Button(
    ventana,
    text="Calcular",
    command=calcular,
    width=20
)

btn_calcular.pack(pady=15)


lbl_resultado = tk.Label(
    ventana,
    text="",
    justify="left",
    font=("Consolas", 11)
)

lbl_resultado.pack(pady=10)


ventana.mainloop()
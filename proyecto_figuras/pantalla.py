#Aqui desarrollara la implementacion de las clases de figuras
#En una interfaz grafica en tkinder

import tkinter as tk
from tkinter import ttk, messagebox

# Importar las clases de figuras (aquí asumo que están accesibles)
from figuras.circulo import Circulo
from figuras.Cuadrado import Cuadrado
from figuras.hexagono import Hexagono
from figuras.octagono import Octagono
from figuras.Paralelogramo import Paralelogramo
from figuras.pentagono import Pentagono
from figuras.rectangulo import Rectangulo
from figuras.Rombo import Rombo
from figuras.Trapecio import Trapecio
from figuras.triangulo import Triangulo



class FiguraApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Calculadora de Figuras")

        # Lista de figuras con sus campos requeridos
        self.figuras = {
            "Círculo": ("Radio",),
            "Cuadrado": ("Lado",),
            "Hexágono": ("Lado",),
            "Octágono": ("Lado",),
            "Paralelogramo": ("Base", "Altura", "Lado"),
            "Pentágono": ("Lado",),
            "Rectángulo": ("Base", "Altura"),
            "Rombo": ("Diagonal Mayor", "Diagonal Menor", "Lado"),
            "Trapecio": ("Base Mayor", "Base Menor", "Altura", "Lado 1", "Lado 2"),
            "Triángulo": ("Lado 1", "Lado 2", "Lado 3"),
        }

        # Dropdown para seleccionar figura
        self.figura_var = tk.StringVar()
        self.figura_combo = ttk.Combobox(root, textvariable=self.figura_var, values=list(self.figuras.keys()), state="readonly")
        self.figura_combo.grid(row=0, column=0, columnspan=2, pady=10, padx=10)
        self.figura_combo.bind("<<ComboboxSelected>>", self.mostrar_campos)

        # Frame para los campos de entrada
        self.campos_frame = tk.Frame(root)
        self.campos_frame.grid(row=1, column=0, columnspan=2, padx=10)

        # Diccionario para guardar referencias a Entry
        self.entradas = {}

        # Botón para calcular
        self.btn_calcular = tk.Button(root, text="Calcular", command=self.calcular)
        self.btn_calcular.grid(row=2, column=0, columnspan=2, pady=10)

        # Labels para resultados
        self.resultado_area = tk.Label(root, text="Área: ")
        self.resultado_area.grid(row=3, column=0, padx=10)

        self.resultado_perimetro = tk.Label(root, text="Perímetro: ")
        self.resultado_perimetro.grid(row=3, column=1, padx=10)

    def mostrar_campos(self, event=None):
        # Limpiar campos anteriores
        for widget in self.campos_frame.winfo_children():
            widget.destroy()
        self.entradas.clear()

        figura = self.figura_var.get()
        campos = self.figuras[figura]

        for i, campo in enumerate(campos):
            label = tk.Label(self.campos_frame, text=f"{campo}:")
            label.grid(row=i, column=0, sticky="e", pady=2)
            entrada = tk.Entry(self.campos_frame)
            entrada.grid(row=i, column=1, pady=2)
            self.entradas[campo] = entrada

    def calcular(self):
        figura = self.figura_var.get()
        if not figura:
            messagebox.showerror("Error", "Seleccione una figura.")
            return

        try:
            # Obtener valores y convertir a float
            valores = {campo: float(self.entradas[campo].get()) for campo in self.figuras[figura]}
        except ValueError:
            messagebox.showerror("Error", "Ingrese valores numéricos válidos.")
            return

        try:
            # Crear instancia de la figura según selección
            if figura == "Círculo":
                f = Circulo(valores["Radio"])
            elif figura == "Cuadrado":
                f = Cuadrado(valores["Lado"])
            elif figura == "Hexágono":
                f = Hexagono(valores["Lado"])
            elif figura == "Octágono":
                f = Octagono(valores["Lado"])
            elif figura == "Paralelogramo":
                f = Paralelogramo(valores["Base"], valores["Altura"], valores["Lado"])
            elif figura == "Pentágono":
                f = Pentagono(valores["Lado"])
            elif figura == "Rectángulo":
                f = Rectangulo(valores["Base"], valores["Altura"])
            elif figura == "Rombo":
                f = Rombo(valores["Diagonal Mayor"], valores["Diagonal Menor"], valores["Lado"])
            elif figura == "Trapecio":
                f = Trapecio(valores["Base Mayor"], valores["Base Menor"], valores["Altura"], valores["Lado 1"], valores["Lado 2"])
            elif figura == "Triángulo":
                f = Triangulo(valores["Lado 1"], valores["Lado 2"], valores["Lado 3"])
            else:
                messagebox.showerror("Error", "Figura no implementada.")
                return

            area = f.calcular_area()
            perimetro = f.calcular_perimetro()

            self.resultado_area.config(text=f"Área: {area:.3f}")
            self.resultado_perimetro.config(text=f"Perímetro: {perimetro:.3f}")

        except Exception as e:
            messagebox.showerror("Error", str(e))


if __name__ == "__main__":
    root = tk.Tk()
    app = FiguraApp(root)
    root.mainloop()
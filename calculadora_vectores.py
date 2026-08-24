"""Calculadora de vectores 2D y 3D.

Ejecute: python calculadora_vectores.py
Use --demo para mostrar una ejecución de ejemplo sin ingresar datos.
"""

from __future__ import annotations

import math
import sys
from dataclasses import dataclass
from typing import Tuple


def formatear(numero: float) -> str:
    """Muestra enteros sin decimales y redondea los demás a 4 cifras."""
    if math.isclose(numero, round(numero), abs_tol=1e-10):
        return str(int(round(numero)))
    return f"{numero:.4f}"


@dataclass(frozen=True)
class Vector:
    componentes: Tuple[float, ...]

    def __post_init__(self) -> None:
        if len(self.componentes) not in (2, 3):
            raise ValueError("Un vector debe tener exactamente 2 o 3 componentes.")

    @property
    def dimension(self) -> int:
        return len(self.componentes)

    def magnitud(self) -> float:
        return math.sqrt(sum(c * c for c in self.componentes))

    def direccion_2d(self) -> float:
        if self.dimension != 2:
            raise ValueError("La dirección angular solo se calcula para vectores 2D.")
        x, y = self.componentes
        if math.isclose(x, 0) and math.isclose(y, 0):
            raise ValueError("El vector nulo no tiene una dirección definida.")
        return math.degrees(math.atan2(y, x))

    def __add__(self, otro: "Vector") -> "Vector":
        self._validar_dimension(otro)
        return Vector(tuple(a + b for a, b in zip(self.componentes, otro.componentes)))

    def __sub__(self, otro: "Vector") -> "Vector":
        self._validar_dimension(otro)
        return Vector(tuple(a - b for a, b in zip(self.componentes, otro.componentes)))

    def punto(self, otro: "Vector") -> float:
        self._validar_dimension(otro)
        return sum(a * b for a, b in zip(self.componentes, otro.componentes))

    def cruz(self, otro: "Vector") -> "Vector":
        """Producto cruz. En 2D devuelve el vector 3D perpendicular (0, 0, z)."""
        self._validar_dimension(otro)
        a = self.componentes + (0.0,) if self.dimension == 2 else self.componentes
        b = otro.componentes + (0.0,) if otro.dimension == 2 else otro.componentes
        ax, ay, az = a
        bx, by, bz = b
        return Vector((ay * bz - az * by, az * bx - ax * bz, ax * by - ay * bx))

    def _validar_dimension(self, otro: "Vector") -> None:
        if self.dimension != otro.dimension:
            raise ValueError("Los dos vectores deben tener la misma dimensión.")

    def __str__(self) -> str:
        etiquetas = ("i", "j", "k")
        forma_cartesiana = []
        for i, componente in enumerate(self.componentes):
            termino = f"{formatear(abs(componente))}{etiquetas[i]}"
            if i == 0:
                forma_cartesiana.append(("-" if componente < 0 else "") + termino)
            else:
                forma_cartesiana.append((" - " if componente < 0 else " + ") + termino)
        return "(" + ", ".join(formatear(c) for c in self.componentes) + ") = " + "".join(forma_cartesiana)


def leer_numero(mensaje: str) -> float:
    while True:
        try:
            # Se acepta coma decimal, común en la notación en español.
            return float(input(mensaje).strip().replace(",", "."))
        except ValueError:
            print("Entrada no válida. Escriba un número, por ejemplo: -2.5 o 3,75.")


def leer_dimension() -> int:
    while True:
        respuesta = input("Dimensión de los vectores (2 o 3): ").strip()
        if respuesta in ("2", "3"):
            return int(respuesta)
        print("Opción no válida. Ingrese únicamente 2 o 3.")


def leer_vector(nombre: str, dimension: int) -> Vector:
    ejes = ("x", "y", "z")[:dimension]
    print(f"\nIngrese las componentes del vector {nombre}:")
    return Vector(tuple(leer_numero(f"  {nombre}{eje} = ") for eje in ejes))


def mostrar_resultados(a: Vector, b: Vector) -> None:
    suma = a + b
    resta = a - b
    print("\n" + "=" * 58)
    print("                 RESULTADOS")
    print("=" * 58)
    print(f"A = {a}")
    print(f"|A| = {formatear(a.magnitud())}")
    print(f"B = {b}")
    print(f"|B| = {formatear(b.magnitud())}")
    if a.dimension == 2:
        for nombre, vector in (("A", a), ("B", b)):
            try:
                print(f"Dirección de {nombre} respecto a +x = {formatear(vector.direccion_2d())}°")
            except ValueError:
                print(f"Dirección de {nombre}: no definida (vector nulo).")
    print("-" * 58)
    print(f"A + B = {suma}")
    print(f"|A + B| = {formatear(suma.magnitud())}")
    print(f"A - B = {resta}")
    print(f"|A - B| = {formatear(resta.magnitud())}")
    print(f"A · B = {formatear(a.punto(b))}")
    print(f"A × B = {a.cruz(b)}")
    print("=" * 58)


def main() -> None:
    print("\nCALCULADORA DE VECTORES 2D Y 3D")
    print("Ingrese las componentes solicitadas. Puede usar coma o punto decimal.")
    while True:
        dimension = leer_dimension()
        a = leer_vector("A", dimension)
        b = leer_vector("B", dimension)
        mostrar_resultados(a, b)
        if input("\n¿Desea realizar otro cálculo? (s/n): ").strip().lower() not in ("s", "si", "sí"):
            print("Gracias por usar la calculadora.")
            break


def demo() -> None:
    print("CALCULADORA DE VECTORES 2D Y 3D — EJECUCIÓN DE EJEMPLO")
    mostrar_resultados(Vector((3, 4, 2)), Vector((1, -2, 5)))


if __name__ == "__main__":
    demo() if "--demo" in sys.argv else main()

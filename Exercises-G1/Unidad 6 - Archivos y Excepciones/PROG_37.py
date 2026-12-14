"""PROG_37 (Unidad 6): Guardar insumos en insumos.txt, contarlos en un diccionario y pedir
precios validando ValueError.
PISTA: La plantilla ya tiene casi toda la lógica armada; solo debes completar archivo.write(insumo
+ "\n") y la multiplicación precio * cantidad."""

insumos = {}

while True:
    insumo = input("Ingrese un insumo (o 'fin' para terminar): ")
    if insumo.lower() == "fin":
        break
    try:
        cantidad = int(input("Cantidad: "))
        precio = float(input("Precio unitario: "))
    except ValueError:
        print("Error: Ingrese valores numéricos válidos.")
        continue
    insumos[insumo] = {"cantidad": cantidad, "precio": precio}
    with open("insumos.txt", "a", encoding="utf-8") as archivo:
        archivo.write(insumo + "\n")

print("\n--- RESUMEN DE INSUMOS ---")
total = 0
for nombre, datos_insumo in insumos.items():
    subtotal = datos_insumo["cantidad"] * datos_insumo["precio"]
    total += subtotal
    print(nombre, "- Cantidad:", datos_insumo["cantidad"], "- Precio unitario:",
          datos_insumo["precio"], "- Subtotal:", subtotal)
print("Total general:", total)

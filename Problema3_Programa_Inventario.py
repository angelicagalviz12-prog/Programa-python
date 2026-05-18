# Rosa Angelica Duarte Galviz
# Grupo 213022_337
# Ingeniería Multimedia
# Código fuente: autoría propia

# Programa de auditoría de inventario
# Reabastecimientos de artículos


articulos = [
    ["A01", "Cuadernos",8, 15],
    ["A02", "Lapices", 20, 10],
    ["A03", "Borradores", 5, 12],
    ["A04", "Colores", 18, 20],
    ["A05", "Marcadores", 2, 20]
]


def calcular_pedido(stock_actual, stock_minimo):
    
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0
 
   
print("LISTA DE REABASTECIMIENTO")
print("---------------------------------------")

   
for articulo in articulos:
    
     codigo = articulo[0]
     nombre = articulo[1]
     stock_actual = articulo[2]
     stock_minimo = articulo[3]
     
     
     cantidad_pedir = calcular_pedido(stock_actual, stock_minimo)
     
     if cantidad_pedir > 0:
         print("Artículo:", nombre)
         print("Cantidad a pedir:", cantidad_pedir)
         print("---------------------------------------")
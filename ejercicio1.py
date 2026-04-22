class ProductoAmazonico:
    total_productos = 0  # atributo de clase

    def __init__(self, nombre, categoria, precio, stock):
        # Validaciones
        if precio <= 0:
            raise ValueError("El precio debe ser mayor a 0")
        if stock < 0:
            raise ValueError("El stock no puede ser negativo")
        if categoria not in ["fruta", "planta medicinal", "artesanía", "alimento"]:
            raise ValueError("Categoría inválida")

        self.nombre = nombre
        self.categoria = categoria
        self.precio = precio
        self.stock = stock
        ProductoAmazonico.total_productos += 1

    def vender(self, cantidad):
        if cantidad > self.stock:
            print("Error: stock insuficiente")
            return False
        self.stock -= cantidad
        return True

    def reabastecer(self, cantidad):
        self.stock += cantidad

    def valor_inventario(self):
        return self.precio * self.stock

    @classmethod
    def desde_cadena(cls, cadena):
        nombre, categoria, precio, stock = cadena.split("|")
        return cls(nombre.strip(), categoria.strip(), float(precio), int(stock))

    def __str__(self):
        return f"{self.nombre} ({self.categoria}) - S/ {self.precio} - Stock: {self.stock} unidades"

    def __repr__(self):
        return f"ProductoAmazonico('{self.nombre}', '{self.categoria}', {self.precio}, {self.stock})"


# Programa de prueba
if __name__ == "__main__":
    p1 = ProductoAmazonico("Aguaje", "fruta", 5.0, 100)
    p2 = ProductoAmazonico("Camu Camu", "fruta", 8.0, 50)
    p3 = ProductoAmazonico("Uña de Gato", "planta medicinal", 12.0, 30)
    p4 = ProductoAmazonico("Chonta", "alimento", 6.0, 20)
    p5 = ProductoAmazonico("Collar artesanal", "artesanía", 15.0, 10)

    p6 = ProductoAmazonico.desde_cadena("Sacha Inchi | alimento | 10.0 | 40")

    p1.vender(20)
    p2.vender(100)  # error
    p3.reabastecer(10)

    productos = [p1, p2, p3, p4, p5, p6]
    for prod in productos:
        print(prod)

    print("Total productos:", ProductoAmazonico.total_productos)
    print("Valor inventario total:", sum(p.valor_inventario() for p in productos))

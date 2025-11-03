
class Cine:
    """
    Sistema de gestión para un cine que incluye compra de boletos, promociones, snacks y control de cupos.
    """
    funciones = {}  # Almacena las funciones y su disponibilidad
    precios = {
        "adulto": {"normal": 10, "vip": 15},
        "niño": {"normal": 7, "vip": 10},
        "tercera_edad": {"normal": 8, "vip": 12}
    }
    snacks = {"combo1\n Combo Infantil - Palomitas pequeñas + Jugo + Chocolate": 5, "combo2\nCombo Clásico - Palomitas grandes + Gaseosa mediana": 8, "combo3\nCombo Premium - Palomitas grandes + Nachos con queso + 2 Gaseosas grandes": 12}  # Precios de snacks
    promociones = {"2x1": "antes de las 3", "descuento_funcion": "Descuento especial"}  # Promociones especiales
    descuentos_funciones = {"Pelicula Especial": 0.15}  # 15% de descuento en funciones específicas
    
    def agregar_funcion(self):
        """Permite al usuario ingresar una nueva función al sistema."""
        try:
            nombre = input("Ingrese el nombre de la película: ")
            horario = input("Ingrese el horario de la función (ejemplo: 14:00): ")
            asientos_disponibles = int(input("Ingrese el número de asientos disponibles: "))

            print("\nSeleccione una promoción:")
            print("1. Ninguna")
            print("2. 2x1 (antes de las 3 PM)")
            print("3. Descuento en snacks con combo de boletos VIP")
            print("4. Descuento familiar (2 adultos y 2 niños)")
            print("5. Descuento especial (15% en todas las entradas)")
            promocion = int(input("Seleccione una opción (1-5): "))

            if promocion == 1:
                promocion_seleccionada = None
            elif promocion == 2:
                promocion_seleccionada = "2x1"
            elif promocion == 3:
                promocion_seleccionada = "descuento_snacks"
            elif promocion == 4:
                promocion_seleccionada = "descuento_familiar"
            elif promocion == 5:
                promocion_seleccionada = "descuento_especial"
            else:
                print("Opción no válida. Se asignará 'Ninguna'.")
                promocion_seleccionada = None

            Cine.funciones[nombre] = {
                "horario": horario,
                "asientos_disponibles": asientos_disponibles,
                "promocion": promocion_seleccionada
            }
            print(f"Función '{nombre}' agregada con éxito.")
        except ValueError: 
            print("Error: Ingrese un número válido para los asientos.")

    def mostrar_funciones(self):
        """Muestra un listado de todas las funciones disponibles."""
        print("\nFunciones disponibles:")
        if not Cine.funciones:
            print("No hay funciones disponibles actualmente.")
        else:
            for funcion, detalles in Cine.funciones.items():
                promo = f" (Promoción: {detalles['promocion']})" if detalles["promocion"] else ""
                print(f"{funcion} - Horario: {detalles['horario']} - Asientos disponibles: {detalles['asientos_disponibles']}{promo}")

    def convertir_tipo_persona(self, tipo):
        """Convierte el número ingresado al tipo de persona correspondiente."""
        tipos = {
            "1": "adulto",
            "2": "niño",
            "3": "tercera_edad"
        }
        return tipos.get(str(tipo))

    def convertir_tipo_asiento(self, tipo):
        """Convierte el número ingresado al tipo de asiento correspondiente."""
        tipos = {
            "1": "normal",
            "2": "vip"
        }
        return tipos.get(str(tipo))

    def comprar_boletos(self):
        """Permite al usuario comprar boletos para una función específica."""
        self.mostrar_funciones()
        funcion = input("\nSeleccione la función deseada: ")

        if funcion not in Cine.funciones:
            print("La función seleccionada no existe.")
            return

        try:
            cantidad_boletos = int(input("¿Cuántos boletos desea comprar? "))
            if Cine.funciones[funcion]["asientos_disponibles"] < cantidad_boletos:
                print("No hay suficientes asientos disponibles.")
                return
        except ValueError:
            print("Error: Ingrese un número válido.")
            return

        boletos = []
        for i in range(cantidad_boletos):
            print(f"\nBoleto {i + 1}:")
            tipo_persona = input("Ingrese el tipo de persona (1. Adulto / 2. Niño / 3. Tercera Edad): ")
            tipo_asiento = input("Ingrese el tipo de asiento (1. Normal / 2. VIP): ")
            
            tipo_persona_convertido = self.convertir_tipo_persona(tipo_persona)
            tipo_asiento_convertido = self.convertir_tipo_asiento(tipo_asiento)
            
            if not tipo_persona_convertido or not tipo_asiento_convertido:
                print("Error: Tipo de persona o asiento no válido.")
                return
                
            boletos.append({
                "tipo_persona": tipo_persona_convertido, 
                "tipo_asiento": tipo_asiento_convertido
            })

        # Snacks
        agregar_snacks = input("¿Desea agregar snacks? (1. Sí / 2. No): ")
        snacks = {}
        if agregar_snacks == "1":
            for snack, precio in Cine.snacks.items():
                try:
                    cantidad = int(input(f"Ingrese la cantidad de {snack} (${precio} c/u): "))
                    if cantidad > 0:
                        snacks[snack] = cantidad
                except ValueError:
                    print(f"Error: Cantidad no válida para {snack}. Se omitirá este snack.")

        self.procesar_compra(funcion, boletos, snacks)

    def calcular_descuentos(self, funcion, boletos, subtotal_boletos):
        """Calcula todos los descuentos aplicables."""
        descuentos = {}
        
        # Descuento por grupo (5 o más boletos)
        if len(boletos) >= 5:
            descuentos['grupo'] = subtotal_boletos * 0.10
        
        # Obtener la promoción de la función
        promocion = self.funciones[funcion]['promocion']
        
        if promocion:
            # Promoción 2x1 antes de las 3 PM
            if promocion == "2x1":
                try:
                    hora_funcion = int(self.funciones[funcion]["horario"].split(":")[0])
                    if hora_funcion < 15:  # Antes de las 3 PM
                        descuentos['2x1'] = (subtotal_boletos / 2)  # 50% de descuento
                except ValueError:
                    print("Error: Formato de hora inválido")
            
            # Descuento familiar
            elif promocion == "descuento_familiar":
                adultos = sum(1 for b in boletos if b['tipo_persona'] == 'adulto')
                ninos = sum(1 for b in boletos if b['tipo_persona'] == 'niño')
                if adultos >= 2 and ninos >= 2:
                    descuentos['familiar'] = subtotal_boletos * 0.20  # 20% de descuento
            
            # Descuento en snacks para boletos VIP
            elif promocion == "descuento_snacks":
                boletos_vip = sum(1 for b in boletos if b['tipo_asiento'] == 'vip')
                if boletos_vip >= 3:
                    descuentos['snacks_vip'] = subtotal_boletos * 0.15  # 15% de descuento
            
            # Descuento especial
            elif promocion == "descuento_especial":
                descuentos['especial'] = subtotal_boletos * 0.15  # 15% de descuento

        return descuentos

    def procesar_compra(self, funcion, boletos, snacks):
        """Procesa la compra de boletos y snacks."""
        try:
            # Mostrar precio individual por boleto
            print("\nDetalle de boletos:")
            subtotal_boletos = 0
            for i, boleto in enumerate(boletos, 1):
                precio = Cine.precios[boleto["tipo_persona"]][boleto["tipo_asiento"]]
                subtotal_boletos += precio
                print(f"Boleto {i} ({boleto['tipo_persona']} - {boleto['tipo_asiento']}): ${precio:.2f}")

            # Calcular descuentos
            descuentos = self.calcular_descuentos(funcion, boletos, subtotal_boletos)
            
            # Calcular subtotal de snacks
            subtotal_snacks = sum(Cine.snacks[s] * q for s, q in snacks.items())
            
            # Calcular totales
            total_descuentos = sum(descuentos.values())
            subtotal = subtotal_boletos - total_descuentos + subtotal_snacks
            iva = subtotal * 0.14
            total = subtotal + iva

            # Actualizar asientos disponibles
            Cine.funciones[funcion]["asientos_disponibles"] -= len(boletos)

            # Mostrar resumen de compra
            print("\nResumen de Compra:")
            print(f"Subtotal boletos: ${subtotal_boletos:.2f}")
            
            # Mostrar descuentos aplicados
            for tipo_descuento, monto in descuentos.items():
                print(f"Descuento {tipo_descuento}: -${monto:.2f}")
            
            if snacks:
                print("\nDetalle de snacks:")
                for snack, cantidad in snacks.items():
                    precio_total = Cine.snacks[snack] * cantidad
                    print(f"{snack} x{cantidad}: ${precio_total:.2f}")
                print(f"Subtotal snacks: ${subtotal_snacks:.2f}")

            print(f"\nSubtotal antes de IVA: ${subtotal:.2f}")
            print(f"IVA (14%): ${iva:.2f}")
            print(f"Total a pagar: ${total:.2f}")

        except KeyError:
            print("Error al procesar la compra: datos inválidos.")
            return


if __name__ == "__main__":
    cine = Cine()
    while True:
        print("\n1. Agregar función\n2. Mostrar funciones\n3. Comprar boletos\n4. Salir")
        opcion = input("Seleccione una opción: ")
        if opcion == "1":
            cine.agregar_funcion()
        elif opcion == "2":
            cine.mostrar_funciones()
        elif opcion == "3":
            cine.comprar_boletos()
        elif opcion == "4":
            break
        else:
            print("Opción no válida. Intente de nuevo.")
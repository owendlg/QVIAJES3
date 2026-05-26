from models.usuario import Usuario
from data.vuelos_data import vuelos
from services.reserva_service import hacer_reservas
from utils.validaciones import pedir_numero_positivo, pedir_texto, pedir_documento

usuarios = []
cantidad = pedir_numero_positivo("¿Cuántos usuarios desea registrar?: ")

for i in range(cantidad):
    print(f"\nUsuario {i+1}")
    nombre    = pedir_texto("Nombre: ")
    documento = pedir_documento("Documento: ")
    usuarios.append(Usuario(nombre, documento))

print("\n--- USUARIOS REGISTRADOS ---")
for u in usuarios:
    print(u.nombre, "-", u.documento)

reservas = hacer_reservas(usuarios, vuelos)

print("\n--- RESERVAS GENERADAS ---")
for r in reservas:
    print(f"\nUsuario:  {r.usuario.nombre}")
    print(f"Destino:  {r.vuelo.destino}")
    print(f"Hora:     {r.vuelo.hora}")
    print(f"Avión:    {r.vuelo.avion}")
    print(f"Asiento:  {r.asiento}")
    print(f"Código:   {r.codigo}")
    print(f"Total:    ${r.vuelo.precio:,}")

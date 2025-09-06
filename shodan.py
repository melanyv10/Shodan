# shodan_guatemala.py
import shodan
from collections import defaultdict

# ==============================
# CONFIGURACIÓN DEL USUARIO
# ==============================
API_KEY = "TU_API_KEY_DE_SHODAN"  # Reemplaza con tu API Key de Shodan
CARNET = "1990-21-18658"
NOMBRE = "Melany Adriana Locon Velasquez"
CURSO = "Seguridad Informática"
SECCION = "B"

# ==============================
# SCRIPT PRINCIPAL
# ==============================
def main():
    # Inicializar API
    api = shodan.Shodan(API_KEY)

    try:
        # Consulta con filtro (Guatemala, sin usar org:)
        query = 'country:"GT"'
        results = api.search(query)

        print("=" * 50)
        print(f"CARNET: {CARNET}")
        print(f"NOMBRE: {NOMBRE}")
        print(f"CURSO: {CURSO} | SECCIÓN: {SECCION}")
        print("=" * 50)

        # Mostrar resultados en consola
        print("\n[RESULTADOS DE SHODAN EN GUATEMALA]")
        puerto_count = defaultdict(int)
        ip_set = set()

        for match in results['matches']:
            ip = match['ip_str']
            puerto = match['port']
            ip_set.add(ip)
            puerto_count[puerto] += 1

            print(f"IP: {ip} | Puerto: {puerto} | Org: {match.get('org', 'N/A')}")

        # Resumen
        print("\n" + "=" * 50)
        print("[RESUMEN]")
        print(f"Total de direcciones IP identificadas: {len(ip_set)}")
        print("Total de IPs por puerto abierto:")
        for puerto, cantidad in puerto_count.items():
            print(f"  - Puerto {puerto}: {cantidad} IPs")

    except shodan.APIError as e:
        print(f"Error en la API: {e}")


if __name__ == "__main__":
    main()

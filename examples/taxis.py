import argparse

def config_parser():
    parser = argparse.ArgumentParser(
        description="Procesa correos de recibos de taxis",
        epilog="Ejemplo de uso: python taxis.py --mailbox bandeja/",
        add_help=True
    )
    parser.add_argument('-f', '--file', type=str, help='Ruta del buzón de correos', default='./bandeja/')
    parser.add_argument('-v', '--verbose', action='store_true', help='Modo verboso')
    return parser

def procesar_correos(mailbox_path, verbose=False):
    if verbose:
        print(f"Procesando correos en: {mailbox_path}")
    # Aquí iría la lógica para leer correos, filtrar recibos de taxis, etc.
    print(f"[Ejemplo] Leyendo correos de {mailbox_path}...")
    # Simulación de resultado
    print("[Ejemplo] Recibo encontrado: taxi_12345.pdf, Monto: $250.00")

def main():
    parser = config_parser()
    args = parser.parse_args()
    procesar_correos(args.file, args.verbose)

if __name__ == "__main__":
    main()
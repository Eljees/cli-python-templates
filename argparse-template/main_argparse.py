import argparse

def config_parser():
    parser = argparse.ArgumentParser(
        description="CLI con argparse",
        epilog="Ejemplo de uso: python main_argparse.py --file archivo.txt",
        add_help=True
    )
    parser.add_argument('-f', '--file', type=str, help='Ruta del archivo de entrada', default='input.txt')
    parser.add_argument('-v', '--verbose', action='store_true', help='Modo verboso')
    return parser

def main():
    parser = config_parser()
    args = parser.parse_args()

    if args.verbose:
        print("Modo verboso activado")
    print(f"Archivo de entrada: {args.file}")

if __name__ == "__main__":
    main()
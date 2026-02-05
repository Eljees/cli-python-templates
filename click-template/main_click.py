import click

@click.command()
@click.option('--file', '-f', default='input.txt', help='Ruta del archivo de entrada')
@click.option('--verbose', '-v', is_flag=True, help='Modo verboso')
def main(file, verbose):
    if verbose:
        click.echo("Modo verboso activado")
    click.echo(f"Archivo de entrada: {file}")

if __name__ == "__main__":
    main()
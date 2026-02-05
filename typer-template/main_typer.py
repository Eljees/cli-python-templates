import typer

app = typer.Typer()

@app.command()
def main(file: str = typer.Option("input.txt", "--file", "-f", help="Ruta del archivo de entrada"),
         verbose: bool = typer.Option(False, "--verbose", "-v", help="Modo verboso")):
    if verbose:
        typer.echo("Modo verboso activado")
    typer.echo(f"Archivo de entrada: {file}")

if __name__ == "__main__":
    app()
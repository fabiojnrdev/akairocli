import sys

def run_cli():
    import cli
    cli.main()

def run_gui():
    import gui

if __name__ == "__main__":
    args = sys.argv[1:]


    if len(args) == 0:
        run_gui()
    else:
        mode = args[0].lower()

        if mode == "cli":
            run_cli()
        elif mode == "gui":
            run_gui()
        else:
            print(f"Modo desconhecido: {mode}")
            print("Use: python main.py [cli|gui]")

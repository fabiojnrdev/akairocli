import argparse
from core import rename_files, convert_images, organize_pdfs

'''Função principal para lidar com argumentos de linha de comando'''
def main():
    parser = argparse.ArgumentParser(description="Akairo CLI - Ferramenta para manipulação de arquivos")
    sub = parser.add_subparsers(dest="command")

    r = sub.add_parser("rename")
    r.add_argument("directory")
    r.add_argument("prefix")

    c = sub.add_parser("convert")
    c.add_argument("directory")
    c.add_argument("target_format")

    o = sub.add_parser("organize")
    o.add_argument("directory")

    args = parser.parse_args()

    if args.command is None:
        parser.print_help()
        return

    if args.command == "rename":
        rename_files(args.directory, args.prefix)
    elif args.command == "convert":
        convert_images(args.directory, args.target_format)
    elif args.command == "organize":
        organize_pdfs(args.directory)


if __name__ == "__main__":
    main()

from pathlib import Path
import shutil
from PIL import Image

# ---------------------------------------------------------
# Utilidades internas
# ---------------------------------------------------------

def ensure_directory(path: str) -> Path:
    """Valida e retorna o Path do diretório."""
    dir_path = Path(path)
    if not dir_path.exists() or not dir_path.is_dir():
        raise FileNotFoundError(f"Diretório não encontrado: {path}")
    return dir_path


def list_files(directory: Path):
    """Retorna apenas arquivos (ignora pastas)."""
    return [f for f in directory.iterdir() if f.is_file()]


# ---------------------------------------------------------
# 1. Renomear arquivos
# ---------------------------------------------------------

def rename_files(directory: str, prefix: str, progress_callback=None):
    dir_path = ensure_directory(directory)
    files = list_files(dir_path)

    for index, file in enumerate(files):
        new_name = f"{prefix}_{index}{file.suffix}"

        # evita colisão de nomes
        counter = index
        while (dir_path / new_name).exists():
            counter += 1
            new_name = f"{prefix}_{counter}{file.suffix}"

        file.rename(dir_path / new_name)

        if progress_callback:
            progress_callback(index + 1, len(files))


# ---------------------------------------------------------
# 2. Converter imagens
# ---------------------------------------------------------

VALID_IMAGE_EXT = ['.jpg', '.jpeg', '.png', '.bmp', '.gif']

def convert_images(directory: str, target_format: str, progress_callback=None):
    dir_path = ensure_directory(directory)
    target_format = target_format.lower().replace(".", "")
    
    files = [f for f in list_files(dir_path) if f.suffix.lower() in VALID_IMAGE_EXT]

    for index, file in enumerate(files):
        new_file = file.with_suffix(f".{target_format}")

        try:
            with Image.open(file) as img:
                img.save(new_file)
        except Exception as e:
            print(f"Erro ao converter {file.name}: {e}")

        if progress_callback:
            progress_callback(index + 1, len(files))


# ---------------------------------------------------------
# 3. Organizar PDFs
# ---------------------------------------------------------

def organize_pdfs(directory: str, progress_callback=None):
    dir_path = ensure_directory(directory)
    files = [f for f in list_files(dir_path) if f.suffix.lower() == ".pdf"]

    for index, file in enumerate(files):
        first_char = file.stem[0].upper() if file.stem else "_"
        target_dir = dir_path / first_char
        target_dir.mkdir(exist_ok=True)

        shutil.move(str(file), target_dir / file.name)

        if progress_callback:
            progress_callback(index + 1, len(files))

def read_file(file_path: str) -> set:
    """Зчитує рядки з файлу та повертає їх у вигляді множини (без пробілів на кінцях)"""
    try:
        with open(file_path, 'r', encoding='utf-8') as file:
            return set(line.strip() for line in file if line.strip())
    except FileNotFoundError:
        return set()

def write_to_file(file_path: str, lines: set):
    """Записує множину рядків у файл."""
    with open(file_path, 'w', encoding='utf-8') as file:
        for line in sorted(lines):
            file.write(f"{line}\n")
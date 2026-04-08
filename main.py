def read_file(file_path: str) -> set:
    """Зчитує рядки з файлу та повертає їх у вигляді множини (без пробілів на кінцях)"""
    try:
        with open(file_path, 'r', encoding='utf-8') as file:
            return set(line.strip() for line in file if line.strip())
    except FileNotFoundError:
        return set()

def write_to_file(file_path: str, lines: set):
    """Записує множину рядків у файл"""
    with open(file_path, 'w', encoding='utf-8') as file:
        for line in sorted(lines):
            file.write(f"{line}\n")

def process_files(file1_path: str, file2_path: str, same_path: str, diff_path: str):
    """Зчитує файли, порінює їх та записуж результат у нові файли"""
    lines1 = read_file(file1_path)
    lines2 = read_file(file2_path)

    same_lines = lines1.intersection(lines2)

    diff_lines = lines1.symmetric_difference(lines2)
    write_to_file(same_path, same_lines)
    write_to_file(diff_path, diff_lines)

if __name__ == '__main__':
    process_files("file1.txt", "file2.txt", "same.txt", "diff.txt")
    print("Успішно виконно")
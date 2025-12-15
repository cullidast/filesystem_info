import os
import stat
import sys
import platform

# Для Windows — получение типа файловой системы через WinAPI
if sys.platform == "win32":
    import ctypes
    from ctypes import wintypes

def get_filesystem_info():
    """
    Вывод информации о файловой системе в зависимости от ОС.
    """
    system = platform.system()
    print(f"Операционная система: {system}")
    print("=" * 60)

    if system == "Windows":
        # Windows: получаем информацию через GetDiskFreeSpaceEx и GetVolumeInformation
        drive = os.getcwd()[:3]  # например, "C:\\"
        if not drive.endswith("\\"):
            drive += "\\"

        # Получаем свободное и общее место
        free_bytes = ctypes.c_ulonglong(0)
        total_bytes = ctypes.c_ulonglong(0)
        ctypes.windll.kernel32.GetDiskFreeSpaceExW(
            drive, None, ctypes.byref(total_bytes), ctypes.byref(free_bytes)
        )

        # Получаем тип файловой системы
        volume_name = wintypes.create_unicode_buffer(1024)
        fs_name = wintypes.create_unicode_buffer(1024)
        serial_number = wintypes.DWORD()
        max_component_len = wintypes.DWORD()
        file_system_flags = wintypes.DWORD()

        success = ctypes.windll.kernel32.GetVolumeInformationW(
            drive,
            volume_name,
            len(volume_name),
            ctypes.byref(serial_number),
            ctypes.byref(max_component_len),
            ctypes.byref(file_system_flags),
            fs_name,
            len(fs_name)
        )

        fs_type = fs_name.value if success else "Unknown"

        print(f"Диск:                           {drive}")
        print(f"Тип файловой системы:           {fs_type}")
        print(f"Общий размер:                   {total_bytes.value} байт")
        print(f"Свободно:                       {free_bytes.value} байт")
        print("(Блоки/inodes в Windows не используются как в Unix)")
        print("-" * 50)

    elif system == "Linux" or system == "Darwin":  # Darwin = macOS
        path = '/'
        try:
            statvfs = os.statvfs(path)
            print(f"Путь:                           {path}")
            print(f"Размер блока (f_bsize):         {statvfs.f_bsize} байт")
            print(f"Общее количество блоков:        {statvfs.f_blocks}")
            print(f"Свободных блоков:               {statvfs.f_bfree}")
            print(f"Свободно для пользователя:      {statvfs.f_bavail}")
            print(f"Всего inodes:                   {statvfs.f_files}")
            print(f"Свободных inodes:               {statvfs.f_ffree}")

            # Попытка определить тип ФС через /proc/mounts (только Linux)
            if system == "Linux":
                fs_type = "Unknown"
                try:
                    with open('/proc/mounts', 'r') as f:
                        for line in f:
                            parts = line.split()
                            if len(parts) >= 3 and parts[1] == '/':
                                fs_type = parts[2]
                                break
                    print(f"Тип файловой системы:           {fs_type}")
                except:
                    pass
            print("-" * 50)
        except OSError as e:
            print(f"Ошибка при получении информации о ФС: {e}")
    else:
        print("Неподдерживаемая ОС")

def get_file_info(filepath):
    """
    Вывод информации о файле (работает везде).
    """
    if not os.path.exists(filepath):
        print(f"Файл не найден: {filepath}")
        return

    try:
        stat_info = os.stat(filepath)
        print(f"Информация о файле: {filepath}")
        print(f"inode / File ID:                {getattr(stat_info, 'st_ino', 'N/A')}")
        
        mode = stat_info.st_mode
        if stat.S_ISREG(mode):
            file_type = "Обычный файл"
        elif stat.S_ISDIR(mode):
            file_type = "Директория"
        elif stat.S_ISLNK(mode):
            file_type = "Символическая ссылка"
        elif stat.S_ISCHR(mode):
            file_type = "Символьное устройство"
        elif stat.S_ISBLK(mode):
            file_type = "Блочное устройство"
        elif stat.S_ISFIFO(mode):
            file_type = "FIFO/pipe"
        elif stat.S_ISSOCK(mode):
            file_type = "Сокет"
        else:
            file_type = "Неизвестный тип"
        print(f"Тип файла:                      {file_type}")

        # Права (в Windows — ограниченная поддержка, но os.stat возвращает что-то)
        print(f"Права (oct):                    {oct(stat.S_IMODE(mode))}")
        print(f"Размер файла:                   {stat_info.st_size} байт")
        print(f"Количество ссылок:              {getattr(stat_info, 'st_nlink', 'N/A')}")
        print(f"UID владельца:                  {getattr(stat_info, 'st_uid', 'N/A')}")
        print(f"GID владельца:                  {getattr(stat_info, 'st_gid', 'N/A')}")
        print("-" * 50)
    except Exception as e:
        print(f"Ошибка при анализе файла {filepath}: {e}")

# === Основная программа ===
if __name__ == "__main__":
    # 1. Информация о файловой системе
    get_filesystem_info()

    # 2. Информация о нескольких файлах
    current_script = __file__
    files_to_check = [current_script]

    # Добавим типичные файлы в зависимости от ОС
    system = platform.system()
    if system == "Linux":
        if os.path.exists("/etc/passwd"):
            files_to_check.append("/etc/passwd")
        if os.path.exists("/bin/ls"):
            files_to_check.append("/bin/ls")
    elif system == "Windows":
        if os.path.exists("C:\\Windows\\System32\\notepad.exe"):
            files_to_check.append("C:\\Windows\\System32\\notepad.exe")
        if os.path.exists("C:\\Windows\\win.ini"):
            files_to_check.append("C:\\Windows\\win.ini")

    for f in files_to_check:
        if os.path.exists(f):
            get_file_info(f)
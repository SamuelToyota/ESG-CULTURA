"""Copia a base para a Área de Trabalho, sem substituir pastas existentes."""
from pathlib import Path
import os
import shutil
import subprocess
import sys
import winreg


def main():
    source = Path(__file__).resolve().parent.parent
    with winreg.OpenKey(
        winreg.HKEY_CURRENT_USER,
        r"Software\Microsoft\Windows\CurrentVersion\Explorer\User Shell Folders",
    ) as key:
        desktop_value = winreg.QueryValueEx(key, "Desktop")[0]
    desktop = Path(os.path.expandvars(desktop_value)).resolve(strict=True)
    target = desktop / "CULTURA ESG"
    if target.exists():
        raise SystemExit(f"A pasta já existe e foi preservada: {target}")
    shutil.copytree(source, target, ignore=shutil.ignore_patterns(
        ".venv", ".env", "__pycache__", "*.pyc", "db.sqlite3", "staticfiles"
    ))
    subprocess.run([sys.executable, str(target / "scripts" / "bootstrap.py")], check=True)
    print(f"Projeto pronto: {target}")
    os.startfile(str(target))


if __name__ == "__main__":
    main()

"""Prepara o projeto após uma cópia para outra pasta ou computador."""
from pathlib import Path
from importlib.metadata import PackageNotFoundError, distribution
import secrets
import shutil
import subprocess
import venv

ROOT = Path(__file__).resolve().parent.parent


def copy_local_dependencies():
    """Reutiliza cópias locais verificadas, quando disponíveis nesta máquina."""
    lock = ROOT / "requirements-local.txt"
    if not lock.exists():
        return False
    distributions = []
    for line in lock.read_text(encoding="utf-8").splitlines():
        name, version = line.split("==", 1)
        try:
            installed = distribution(name)
        except PackageNotFoundError:
            return False
        if installed.version != version:
            return False
        distributions.append(installed)
    target = ROOT / ".venv" / "Lib" / "site-packages"
    for installed in distributions:
        origin = Path(installed.locate_file("")).resolve()
        for file in installed.files or []:
            source = Path(installed.locate_file(file)).resolve()
            if source.is_relative_to(origin) and source.is_file():
                destination = target / source.relative_to(origin)
                if source != destination.resolve():
                    destination.parent.mkdir(parents=True, exist_ok=True)
                    shutil.copy2(source, destination)
    return True


def main():
    python = ROOT / ".venv" / "Scripts" / "python.exe"
    if not python.exists():
        venv.EnvBuilder(with_pip=True).create(ROOT / ".venv")
    if copy_local_dependencies():
        subprocess.run([str(python), "-m", "pip", "check"], check=True, cwd=ROOT)
    else:
        subprocess.run([
            str(python), "-m", "pip", "install", "-r", str(ROOT / "requirements.txt")
        ], check=True, cwd=ROOT)
    env_file = ROOT / ".env"
    if not env_file.exists():
        template = (ROOT / ".env.example").read_text(encoding="utf-8")
        env_file.write_text(
            template.replace("SUBSTITUA_POR_UMA_CHAVE_GERADA", secrets.token_urlsafe(50)),
            encoding="utf-8",
        )
    for command in ("migrate", "check"):
        subprocess.run([str(python), "manage.py", command], check=True, cwd=ROOT)


if __name__ == "__main__":
    main()

"""
Builds a delivery package for a cut-off: the records, the test evidence, the
signed actas and the git history of both repositories over a period.

Usage:
    python scripts/empaquetar_entrega.py NAME SINCE UNTIL [EXTRA ...]

    NAME   folder and zip to create next to this repository, e.g. entrega-semana12
    SINCE  first day of the period, YYYY-MM-DD (git log --since)
    UNTIL  last day of the period, YYYY-MM-DD, included
    EXTRA  any other files to include as they are (a signed acta, a letter)

The frontend repository is expected next to this one, as ../FrontendFinanceApp
or ../../FrontendFinanceApp. Nothing secret is copied: only docs/ files and
git logs, which are already public in the repositories.
"""
import shutil
import subprocess
import sys
from datetime import date, timedelta
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
DOCS = REPO / "docs"

RECORDS = [
    "defects.md", "horas.md", "kpis.md", "gastos.md",
    "reporte-pruebas.md", "arquitectura-operacion.md", "manual-usuario.md",
]
FOLDERS = ["pruebas", "hitos", "manual"]


def frontend_repo() -> Path:
    for candidate in (REPO.parent / "FrontendFinanceApp", REPO.parent.parent / "FrontendFinanceApp"):
        if (candidate / ".git").exists():
            return candidate
    sys.exit("Frontend repository not found next to this one.")


def git_log(repo: Path, since: str, until: str) -> str:
    # --until is exclusive of the day's later hours; ask for the next day.
    until_next = (date.fromisoformat(until) + timedelta(days=1)).isoformat()
    return subprocess.run(
        ["git", "-C", str(repo), "log", "--stat", "--date=iso",
         f"--since={since}", f"--until={until_next}", "main"],
        check=True, capture_output=True, text=True, encoding="utf-8",
    ).stdout


def main() -> None:
    if len(sys.argv) < 4:
        sys.exit(__doc__)
    name, since, until, *extra = sys.argv[1:]
    out = REPO.parent / name
    if out.exists():
        sys.exit(f"{out} already exists; remove it or choose another name.")
    out.mkdir()

    for record in RECORDS:
        if (DOCS / record).exists():
            shutil.copy2(DOCS / record, out / record)
    for folder in FOLDERS:
        if (DOCS / folder).exists():
            shutil.copytree(DOCS / folder, out / folder)
    for path in map(Path, extra):
        shutil.copy2(path, out / path.name)

    (out / "backend-git-log-stat.txt").write_text(git_log(REPO, since, until), encoding="utf-8")
    (out / "frontend-git-log-stat.txt").write_text(
        git_log(frontend_repo(), since, until), encoding="utf-8")

    archive = shutil.make_archive(str(out), "zip", root_dir=out.parent, base_dir=out.name)
    files = sum(1 for p in out.rglob("*") if p.is_file())
    print(f"{archive}: {files} files, period {since} to {until}")


if __name__ == "__main__":
    main()

"""Launch MagicSquare PyQt GUI. Run: python run_gui.py"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / "src"))

if __name__ == "__main__":
    try:
        from boundary.app import main
    except ModuleNotFoundError as exc:
        if exc.name == "PyQt6":
            print(
                "PyQt6가 설치되지 않았습니다.\n"
                "SSL 오류 시: scripts\\install_gui_deps.ps1 실행\n"
                "또는:\n"
                "  py -m pip install --trusted-host pypi.org "
                "--trusted-host pypi.python.org "
                "--trusted-host files.pythonhosted.org PyQt6"
            )
            raise SystemExit(1) from exc
        raise
    raise SystemExit(main())

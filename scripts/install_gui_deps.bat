@echo off
REM Install GUI deps when pip SSL verify fails (corporate proxy / cert issues)
python -m pip install --trusted-host pypi.org --trusted-host pypi.python.org --trusted-host files.pythonhosted.org -r requirements.txt

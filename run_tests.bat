@echo off

echo Installing dependencies...
python -m pip install -r requirements.txt

echo Running tests...
python -m pytest --html=report.html --self-contained-html

pause
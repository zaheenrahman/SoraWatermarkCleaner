@echo off
echo Creating virtual environment...
python -m venv venv

echo.
echo Activating virtual environment...
call venv\Scripts\activate.bat

echo.
echo Installing dependencies...
pip install --upgrade pip
pip install -e .

echo.
echo ====================================
echo Installation complete!
echo ====================================
echo.
echo To activate the environment, run:
echo     venv\Scripts\activate
echo.
echo Then start the app with:
echo     streamlit run app.py
echo.
pause



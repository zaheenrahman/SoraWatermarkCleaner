@echo off
echo Activating virtual environment...
call venv\Scripts\activate.bat

echo.
echo Starting Streamlit app...
streamlit run app.py

pause



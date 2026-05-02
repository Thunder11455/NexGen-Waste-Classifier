@echo off
:: Open VS Code in current folder
code .

:: Give VS Code a moment to open before running the terminal command
timeout /t 3 >nul

:: Run python tetra.py in a new terminal
wt -w 0 nt --title "Classifier" -- python tetra.py

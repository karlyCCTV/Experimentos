@echo off
call palabras.bat
set /p "choice=Quieres jugar en solitario (Enter) o 2 jugadores (Escribe algo)?"
if "%choice%"=="" (
	echo solitario
)
cls
pause	
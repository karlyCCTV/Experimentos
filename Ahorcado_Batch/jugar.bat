@echo off
title Ahorcado en Terminal
call buildlogo.bat nada
:loopstart
	call ahorcado.bat
	echo.
	echo Para jugar otra vez, dale al Enter
	echo Para salir del juego, escribe EXIT
	set /p opcion=
	if /i "%opcion%"=="EXIT" (
		goto loopend
	)
	cls
	goto loopstart
:loopend
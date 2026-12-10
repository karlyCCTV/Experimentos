@echo off
setlocal enabledelayedexpansion
call palabras.bat

call buildlogo.bat nada
echo Quieres jugar en solitario (Enter) o 2 jugadores (Escribe algo)?	
set /p "choice="
if "%choice%"=="" (
	set "choice=%palabra%"
	echo %palabra%
) else (
	echo Escribe la palabra a adivinar
	set /p "choice="
)
cls
set attempts=11
:gameloop
	set "l=0"
	set "i=0"
	call buildui.bat %attempts%
	:ui
		set "char=!choice:~%i%,1!"
		if not defined char goto uiEnd
		if defined correct[%i%] (
			<nul set /p=!correct[%i%]! 
			set /a l+=1
		) else (
			<nul set /p=_ 
		)
		set /a i+=1
		goto ui
	:uiEnd
	echo.

	if %l%==%i% (
	set state=win
		goto gameloopEnd
	)
	
	echo.
	set "gameloop=True"
	echo.

	echo INFO: Las enye no existen, usa n
	echo Te quedan %attempts% intentos
	echo Introduce una letra para adivinar
	set /p "guess="
	set "i=0"
	::check de la longitud para asegurarse que es una letra y no una palabra
	set "char=!guess:~1,1!"
	if defined char goto lengthEnd
	::fin de check
	:check
		set "char=!choice:~%i%,1!"
		if not defined char goto incorrect
		if %char%==%guess% goto correct
		set /a i+=1
		goto check
		:correct
			set correct[%i%]=%guess%
			goto checkEnd
		:incorrect
			set /a attempts-=1
			if %attempts%==0 (
					set "state=lose"
					goto gameloopEnd
			)
			goto checkEnd
	:checkEnd
	cls
	goto gameloop
	:lengthend
	cls
	echo %guess% no es valido
	goto gameloop
	
:gameloopEnd
cls
if %state%==lose (
	call buildlogo.bat %state%
	echo Has perdido
	echo La palabra era %choice%
)
if %state%==win (
	call buildlogo.bat %state%
	echo Has ganado
)
pause
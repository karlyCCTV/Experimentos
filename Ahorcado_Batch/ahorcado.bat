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
set incoList=0
set attempts=11
set alfaLoop=0
:gameloop
	set "l=0"
	set "i=0"
	if defined guess echo Has introducido la letra %guess%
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
	goto alfabeto
	:alfabetoContinue
	echo.
	set "gameloop=True"
	echo.

	echo INFO: Las enye no existen, usa n
	echo Para acabar la partida, escribe EXIT
	echo Te quedan %attempts% intentos
	echo Introduce una letra para adivinar
	set /p "guess="
	if /i "%guess%"=="exit" (
		cls
		call buildlogo.bat nada
		exit /b
	)
	set incoCLoop=0
	::bucle para comprobar que la misma letra incorrecta no se pone dos veces
		:incoCheck
			set incoCheck=!incorrect[%incoCLoop%]!
			if not defined incoCheck goto incoCheckEnd
			if /i %incoCheck%==%guess% goto incoCheckCatch
			set /a incoCLoop+=1	
			goto incoCheck
	:incoCheckCatch
	cls	
	echo Ya has introducido %guess%
	goto gameloop
	:incoCheckEnd
	set "i=0"
	::check de la longitud para asegurarse que es una letra y no una palabra
	set "char=!guess:~1,1!"
	if defined char goto lengthEnd
	::fin de check
	set correctState=
	:check
		set "char=!choice:~%i%,1!"
		if not defined char (
			if defined correctState (
				goto correctEnd
			) else (
				goto incorrect
			)
		)
		if %char%==%guess% goto correct
		set /a i+=1
		goto check
		:correct
			set correctState=True
			set correct[%i%]=%guess%
			set /a i+=1
			goto check
		:incorrect
			set incorrect[%incoList%]=%guess%
			set /a incoList+=1
			set /a attempts-=1
			if %attempts%==0 (
					set "state=lose"
					goto gameloopEnd
			)
			cls
			echo %guess% es incorrecto
			goto gameloop
		:correctEnd
			cls
			echo %guess% es correcto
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
)
if %state%==win (
	call buildlogo.bat %state%
	echo Has ganado
)
pause
echo La palabra era %choice%
exit /b

:alfabeto
set alfabeto[0]=a
set alfabeto[1]=b
set alfabeto[2]=c
set alfabeto[3]=d
set alfabeto[4]=e
set alfabeto[5]=f
set alfabeto[6]=g
set alfabeto[7]=h
set alfabeto[8]=i
set alfabeto[9]=j
set alfabeto[10]=k
set alfabeto[11]=l
set alfabeto[12]=m
set alfabeto[13]=n
set alfabeto[14]=o
set alfabeto[15]=p
set alfabeto[16]=q
set alfabeto[17]=r
set alfabeto[18]=s
set alfabeto[19]=t
set alfabeto[20]=u
set alfabeto[21]=v
set alfabeto[22]=w
set alfabeto[23]=x
set alfabeto[24]=y
set alfabeto[25]=z
set legacyAlfaLoop=-1
set alfaLoop=0
:alfaLoop
	set alfaCheck=!alfabeto[%alfaLoop%]!
	set /a alfaLoop+=1
	set /a legacyAlfaLoop+=1
	if not defined alfaCheck goto alfaLoopEnd
	set alfaInLoop=0
	:alfaInLoop
	set alfaInCheck=!incorrect[%alfaInLoop%]!
	set /a alfaInLoop+=1
	if not defined alfaInCheck goto alfaInLoopEnd
	if !alfaInCheck!==!alfaCheck! (
		set alfabeto[!legacyAlfaLoop!]=_
	)
	goto alfaInLoop
	:alfaInLoopEnd
	<nul set /p=!alfabeto[%legacyAlfaLoop%]!  
	goto alfaLoop
:alfaLoopEnd

goto alfabetoContinue
#_____
#|/  |
#|   o
#|  \|/
#|  / \
#__

import palabras

def monigote(intentos):
  monigote = [
      "_____\n|/  |\n|   o\n|  \\|/\n|  / \\\n__",   
      "_____\n|/  |\n|   o\n|  \\|/\n|  /\n__",   
      "_____\n|/  |\n|   o\n|  \\|/\n|\n__",      
      "_____\n|/  |\n|   o\n|  \\|\n|\n__",
      "_____\n|/  |\n|   o\n|   |\n|\n__",
      "_____\n|/  |\n|   o\n|\n|\n__",
      "_____\n|/  |\n|\n|\n|\n__",
      "_____\n|/\n|\n|\n|\n__",
      "_____\n|\n|\n|\n|\n__",
      "\n|\n|\n|\n|\n__",
      "\n\n\n\n\n__",
      "\n\n\n\n\n"
      ]
  print("\n\n" + monigote[intentos]+"\n\n")

def alphabet(correct, incorrect):
  alphabet = ["a", "b", "c", "d", "e", "f", "g", "h", "i", "j", "k", "l", "m", "n", "o", "p", "q", "r", "s", "t", "u", "v", "w", "x", "y", "z"]
  for x in alphabet:
    if x in correct or x in incorrect:
      print("  ", end= "")
    else:
      print(f" {x} ", end= "")

def make_ui(guess,key,correct):
  count = 0
  for x in key:
    if x in correct:
      count += 1
      print(x, end=" ")
    else:
      print("_ ", end="")
  if len(key) <= count:
    print("\nLetra Adivinada")
    return False
  print("\n\n\n")
  return True

def ahorcado():
  choice = input ("Quieres jugar en solitario o 2 jugadores?\n")
  key = ""
  if choice == "solitario":
      key = palabras.palabras()
  else:
      key = input("Introduce la palabra a adivinar\n")

  print(" \n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n ")

  for x in key:
    print("_ ", end="")

  print("\n")
  gameloop = True
  intentos = 11
  correct = []
  incorrect = []
  while gameloop:
    print("INFO: Las ñ no existen, usa n")
    guess = input("Introduce una letra para adivinar\n")
    print(" \n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n ")
    print("Has introducido la letra " + guess)
    if len(guess) != 1:
      continue
    if guess in incorrect or guess in correct:
      alphabet(correct,incorrect)
      monigote(intentos)
      gameloop = make_ui(guess,key, correct)
      print("Ya has introducido esta letra")    
      continue

    if key.find(guess) == -1:
      
      incorrect.append(guess)
      intentos -= 1
      print("Esa letra no esta en la palabra\n")
      print(f"Te quedan {intentos} intentos\n")
      if (intentos <= 0):
        print("Te has quedado sin intentos")
        gameloop = False
        monigote(0)
        continue
    else:
      correct.append(guess)
    alphabet(correct,incorrect)
    monigote(intentos)
    gameloop = make_ui(guess,key, correct)
  print("Gracias por jugar, la palabra era " + key)

def gameloop():
  choice = ""
  while choice.upper() != "EXIT":
    ahorcado()
    print("Escribe 'EXIT' para dejar de jugar")
    choice = input("Presiona ENTER para jugar otra vez\n")
    print(" \n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n ")

gameloop()
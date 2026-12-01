#_____
#|/  |
#|   o
#|  \|/
#|  / \
#__
def palabras():
    import random
    palabras = [
    "barbero", "almacen", "atun", "anzuelo", "apatico", "avispa", "avestruz", "bacalao", "anestesia", "aurora",
    "abril", "atmosfera", "apartamento", "apellido", "alfombra", "adelante", "apertura", "avance", "azar", "arena",
    "anuncio", "asfalto", "barometro", "aroma", "arbol", "bandido", "aporte", "ampolla", "alga", "aspiradora",
    "bandera", "asistente", "bascula", "actor", "angulo", "aceituna", "arquitecto", "banca", "audacia", "bala",
    "azulejo", "alpinismo", "arma", "apunte", "aventura", "autopista", "avaricia", "alfabeto", "antibiotico", "aguja",
    "apuesta", "amarillo", "alma", "ancla", "bachillerato", "ambicion", "academia", "anteojos", "armario", "acuarela",
    "acero", "ardilla", "almuerzo", "album", "artista", "anoche", "bateria", "asilo", "avellana", "altura",
    "abuelo", "abrazo", "azotea", "barrera", "actitud", "asamblea", "amiga", "autocar", "barco", "argumento",
    "alimento", "almeja", "banco", "arrecife", "ansiedad", "balsa", "alegria", "apetito", "animal", "badminton",
    "ajedrez", "balon", "apariencia", "antologia", "bata", "alhaja", "aula", "azul", "avena", "arana",
    "aplicacion", "alcalde", "agenda", "autografo", "arteria", "armonia", "baranda", "avion", "audifono", "aspirina",
    "bambu", "banquete", "antorcha", "anticipo", "ano", "atencion", "azucar", "astronauta", "ambiente", "asunto",
    "alumno", "abaco", "atajo", "adulto", "ayuda", "bahia", "alberca", "albergue", "arandano", "aviso",
    "almendra", "ajo", "balcon", "almidon", "ballet", "asteroide", "autobus", "arpia", "antiguedad", "ballena",
    "arcilla", "aseo", "acuario", "asombro", "azufre", "arbusto", "barrio", "animo", "bautizo", "arreglo",
    "algodon", "artesano", "altar", "afecto", "aritmetica", "alemania", "ayuno", "alergia", "autoridad", "arroz",
    "amistad", "bacteria", "albahaca", "adorno", "apio", "amigo", "anfibio", "amplificador", "arte", "asiento",
    "barril", "amor", "aldea", "amapola", "acordeon", "arco", "abierto", "almibar", "bagaje", "acuerdo",
    "barbacoa", "albanil", "america", "basilica", "bandeja", "aleta", "batalla", "altavoz", "arado", "alcancia",
    "ahorro", "atril", "bache", "baraja", "almohada", "azafran", "agilidad", "aduana", "agosto", "banda",
    "aria", "aire", "balde", "atleta", "arete", "baloncesto", "astilla", "aguacate", "ave", "bar",
    "ascensor", "ambulancia", "agua", "atardecer", "ausencia", "avenida", "apodo", "aliado", "balanza", "alcohol",
    "arpa", "actividad", "atomo", "alcachofa", "anecdota", "aperitivo", "aguila", "aluminio", "amparo", "abeja",
    "armadillo", "alquiler", "agujero", "adobo", "base", "barniz", "adivinanza", "angel", "aumento", "asado",
    "antifaz", "alamo", "abrigo", "aficion", "aceite", "baile", "arruga", "baston", "babero", "barro",
    "balsamo", "arenque", "aniversario", "atraccion", "barra", "alternativa", "barranco", "aliento", "asma", "aeropuerto",
    "banana", "andamio", "barca", "ala", "aspecto", "anemia", "autor", "abogado", "aplauso", "admirar",
    "bazar", "arnes", "baba", "basura", "banqueta", "alambre", "articulo", "batido", "azucena", "alpaca",
    "angina", "aterrizaje", "astucia", "anillo", "automovil", "baul", "bajada", "alba", "barba", "bano",
    "ataud", "aparato", "alarma", "alivio", "apagador", "antena", "amenaza", "anden", "ataque", "audiencia"
    ]
    return random.choice(palabras)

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
      "|\n|\n|\n|\n__",
      "__",
      ""
      ]
  print("\n\n" + monigote[intentos]+"\n\n")



def ui_make(guess,key,correct):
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

choice = input ("Quieres jugar en solitario o 2 jugadores?")
key = ""
if choice == "solitario":
    key = palabras()
else:
    key = input("Introduce la palabra a adivinar\n")

print(" \n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n ")

for x in key:
  print("_ ", end="")

print("\n")
gameloop = True
intentos = 11
correct = []
incorrect = []
while gameloop:
  guess = input("Introduce una letra para adivinar\n")
  if len(guess) != 1:
    continue

  if key.find(guess) == -1:
      if guess in incorrect:
          continue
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
  monigote(intentos)
  gameloop = ui_make(guess,key, correct)
print("Gracias por jugar, la palabra era " + key)
input("ENTER para salir")
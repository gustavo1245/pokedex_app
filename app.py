from flask import Flask, render_template

app = Flask(__name__)

# Base de datos ficticia de Pokémon
pokedex = [
   {"id": 1, "nombre": "Bulbasaur", "tipo": "Planta/Veneno", "imagen": "bulbasaur.png", "poder": 45, "altura": "0.7m", "peso": "6.9kg"},
   {"id": 4, "nombre": "Charmander", "tipo": "Fuego", "imagen": "charmander.png", "poder": 39, "altura": "0.6m", "peso": "8.5kg"},
   {"id": 7, "nombre": "Squirtle", "tipo": "Agua", "imagen": "squirtle.png", "poder": 44, "altura": "0.5m", "peso": "9.0kg"},
   {"id": 25, "nombre": "Pikachu", "tipo": "Eléctrico", "imagen": "pikachu.png", "poder": 35, "altura": "0.4m", "peso": "6.0kg"},
   {"id": 39, "nombre": "Jigglypuff", "tipo": "Normal/Hada", "imagen": "jigglypuff.png", "poder": 115, "altura": "0.5m", "peso": "5.5kg"},
   {"id": 52, "nombre": "Meowth", "tipo": "Normal", "imagen": "meowth.png", "poder": 40, "altura": "0.4m", "peso": "4.2kg"},
   {"id": 54, "nombre": "Psyduck", "tipo": "Agua", "imagen": "psyduck.png", "poder": 50, "altura": "0.8m", "peso": "19.6kg"},
   {"id": 94, "nombre": "Gengar", "tipo": "Fantasma/Veneno", "imagen": "gengar.png", "poder": 60, "altura": "1.5m", "peso": "40.5kg"},
   {"id": 95, "nombre": "Onix", "tipo": "Roca/Tierra", "imagen": "onix.png", "poder": 35, "altura": "8.8m", "peso": "210.0kg"},
   {"id": 143, "nombre": "Snorlax", "tipo": "Normal", "imagen": "snorlax.png", "poder": 160, "altura": "2.1m", "peso": "460.0kg"}
]

# crea una Ruta llamada "pokemon" para mostrar todos los Pokémon
@app.route("/pokemon")
def mostrar_pokemon():
    return render_template("pokemon.html", pokedex=pokedex)

# Ruta para mostrar un Pokémon por nombre
@app.route("/pokemon/<nombre>")
def mostrar_pokemon_por_nombre(nombre):
    pokemon = next((p for p in pokedex if p["nombre"].lower() == nombre.lower()), None)
    if pokemon:
        return render_template("pokemon_detalle.html", pokemon=pokemon)
    else:
        return "Pokémon no encontrado", 404

# Ruta para mostrar un Pokémon por número en la Pokédex
@app.route("/pokemon/numero/<int:numero>")
def mostrar_pokemon_por_numero(numero):
    pokemon = next((p for p in pokedex if p["id"] == numero), None)
    if pokemon:
        return render_template("pokemon_detalle.html", pokemon=pokemon)
    else:
        return "Pokémon no encontrado", 404

# Ruta para mostrar una cantidad específica de Pokémon
@app.route("/pokemon/cantidad/<int:cantidad>")
def mostrar_cantidad_pokemon(cantidad):
    if cantidad < 1 or cantidad > len(pokedex):
        return "Cantidad no válida", 400
    return render_template("pokemon_cantidad.html", pokedex=pokedex[:cantidad])
# Ruta de error llamada "999" cuando no se encuentra un Pokémon
@app.errorhandler(404)
def pagina_no_encontrada(error):
    return render_template("404.html"), 404
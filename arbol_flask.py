import random

from flask import Flask

app = Flask(__name__)

ALTO = 14
ANCHO = 50
LUCES = ["#ff4d5a", "#ffd166", "#4dabf7", "#e599f7", "#63e6be"]
MENSAJES = ["¡Feliz Navidad!", "0 bugs en producción (ojalá)", "contratenme porfa :)","git commit -m 'natilla y buñuelos'"]


def color(texto, c):
    return f'<span style="color:{c}">{texto}</span>'


def nieve(n):
    return "".join("." if random.random() < 0.04 else " " for _ in range(n))


def adorno():
    if random.random() < 0.2:
        return color("o", random.choice(LUCES))
    return color("*", "#2fbf71")


def dibujar(cuadro):
    centro = ANCHO // 2
    lineas = [nieve(centro) + color("★", "#ffd166") + nieve(centro)]
    for i in range(1, ALTO):
        hojas = "".join(adorno() for _ in range(2 * i + 1))
        lineas.append(nieve(centro - i) + hojas + nieve(centro - i))
    for _ in range(4):
        lineas.append(" " * (centro - 1) + color("|||", "#c8873c"))
    lineas.append("")
    lineas.append(MENSAJES[(cuadro // 8) % len(MENSAJES)].center(ANCHO + 1))
    return "\n".join(lineas)


@app.get("/cuadro/<int:n>")
def cuadro(n):
    return dibujar(n)


@app.get("/")
def inicio():
    return """<!doctype html>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Feliz Navidad</title>
<body style="margin:0;min-height:100vh;display:grid;place-items:center;background:#0b1530;color:white">
<pre id="arbol" style="font:clamp(10px,2.4vw,22px)/1.15 Consolas,monospace"></pre>
<script>
let n = 0;
async function animar(){
  const r = await fetch("/cuadro/" + n++);
  document.getElementById("arbol").innerHTML = await r.text();
  setTimeout(animar, 400);
}
animar();
</script>
"""


if __name__ == "__main__":
    app.run(port=5000, debug=True)

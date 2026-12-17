import sys
from pathlib import Path

aqui = Path(__file__).resolve().parent
sys.path.insert(0, str(aqui.parent / "python"))
from lastyle import App

app = App("Mi botón", 400, 300)

# El estilo es CSS normal
app.style("""
body {
  font-family: system-ui, sans-serif;
  text-align: center;
  padding-top: 40px;
}
button {
  padding: 10px 24px;
  border: 0;
  border-radius: 75px;
  background: #7c5cff;
  color: white;
  font-size: 16px;
  cursor: pointer;
}
button:hover { background: #5a3de0; }
""")

mensaje = app.add("p", "Todavía no has hecho clic")


def al_hacer_clic():
    mensaje.text = "¡Hiciste clic!"


app.add("button", "Haz clic aquí", on_click=al_hacer_clic)

app.run()

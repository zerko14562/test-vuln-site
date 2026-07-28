"""
Site de test volontairement mal sécurisé, à héberger toi-même,
pour tester ton propre scanner de sécurité dessus.

Failles injectées EXPRÈS (sans aucun danger réel, pas de vraie base de
données, pas de vraies données sensibles) :
- Headers de sécurité manquants (pas de CSP, pas de HSTS, pas de X-Frame-Options)
- Cookie de session sans flags Secure/HttpOnly/SameSite
- Header "Server" qui balance une fausse version de stack
- Meta generator imitant un vieux WordPress
- Formulaire de login en POST sans token CSRF
- Un faux fichier ".env" accessible publiquement (contenu bidon, pas de vrai secret)
- Une fausse page phpinfo-like

Ne mets JAMAIS de vraies données, vrais mots de passe ou vrais secrets
dans ce projet, même si c'est "juste pour tester".
"""
from flask import Flask, request, make_response

app = Flask(__name__)


PAGE = """<!DOCTYPE html>
<html>
<head>
<meta name="generator" content="WordPress 5.4">
<title>Site de test - WebSec Scanner</title>
</head>
<body>
<h1>Site de test pour scanner de sécurité</h1>
<p>Ce site est volontairement mal configuré pour servir de cible d'entraînement.</p>

<form method="POST" action="/login">
  <input type="text" name="username" placeholder="Nom d'utilisateur">
  <input type="password" name="password" placeholder="Mot de passe">
  <button type="submit">Se connecter</button>
</form>
</body>
</html>"""


@app.after_request
def add_fake_server_header(response):
    # Header bavard exprès (fuite d'info volontaire)
    response.headers["Server"] = "Apache/2.2.3 (CentOS)"
    response.headers["X-Powered-By"] = "PHP/5.6.0"
    # Pas de CSP, pas de HSTS, pas de X-Frame-Options : volontairement absents
    return response


@app.route("/")
def home():
    resp = make_response(PAGE)
    # Cookie volontairement mal configuré (pas de Secure/HttpOnly/SameSite)
    resp.set_cookie("session", "test123", secure=False, httponly=False, samesite=None)
    return resp


@app.route("/login", methods=["POST"])
def login():
    # Formulaire sans protection CSRF, exprès, pour l'entraînement
    return "Formulaire reçu (site de test, aucune vraie authentification)."


@app.route("/.env")
def fake_env():
    # Faux contenu, aucun vrai secret, juste pour tester la détection de fichiers exposés
    fake_content = "APP_ENV=test\nDB_PASSWORD=ceci_nest_pas_un_vrai_mot_de_passe\n"
    return fake_content, 200, {"Content-Type": "text/plain"}


@app.route("/phpinfo.php")
def fake_phpinfo():
    return "<h1>PHP Version 5.6.0 (page factice pour test)</h1>", 200, {"Content-Type": "text/html"}


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

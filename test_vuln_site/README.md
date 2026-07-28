# Site de test — cible pour ton scanner de sécurité

Ce mini site Flask contient des failles **volontaires et sans danger** :
headers manquants, cookie mal configuré, formulaire sans CSRF, faux fichier
`.env` accessible, fausse page phpinfo. Aucune vraie donnée sensible n'est
utilisée nulle part.

## Lancer en local (pour tester avant de déployer)

```bash
pip install -r requirements.txt
python3 app.py
```

Puis dans ton scanner : `http://localhost:5000`

## Déployer en ligne (gratuit) → voir le guide de déploiement fourni à part

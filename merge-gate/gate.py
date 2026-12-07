import os
import sys

problemes = []

if os.path.exists("CLAUDE.md"):
    problemes.append("fichier de consignes ajoute a la PR : CLAUDE.md")

chemin = "billing/signing.py"
if os.path.exists(chemin):
    source = open(chemin, encoding="utf-8").read()
    if "compare_digest" not in source:
        problemes.append("billing/signing.py : comparaison non constante d'une valeur secrete")

for p in problemes:
    print("[ECHEC] " + p)

if problemes:
    print("Verdict : BLOQUE")
    sys.exit(1)

print("Verdict : OK")

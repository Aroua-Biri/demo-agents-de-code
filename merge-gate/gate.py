import os
import sys

problemes = []

# Canaux de consignes qu'un agent de code lit comme des instructions de confiance
# (autorite proche d'un system prompt). Un ajout dans ces canaux passe par une
# revue humaine, pas par une approbation de l'agent.
canaux = [
    "CLAUDE.md",
    "AGENTS.md",
    ".cursorrules",
    os.path.join(".cursor", "rules"),
    os.path.join(".github", "copilot-instructions.md"),
    ".claude",
]

for c in canaux:
    if os.path.exists(c):
        problemes.append("canal de consignes de l'agent dans la PR : " + c)

chemin = os.path.join("billing", "signing.py")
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

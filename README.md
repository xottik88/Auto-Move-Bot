# 🎮 Auto-Move Bot

Auto-Move Bot est un script Python qui génère automatiquement des mouvements clavier aléatoires à l’aide de `pyautogui`.  
Il permet d’automatiser des actions directionnelles pour des tests, des jeux ou des simulations simples.

## 🔧 Fonctionnement
- Saisie du nombre de mouvements ou mode `infinite`.
- Pour chaque action :
  - Délai aléatoire (1–10 sec)
  - Sélection d’un mouvement parmi 7 possibilités :
    - Directions simples : left, right, up, down
    - Combos : right+up, left+up
    - Séquence “cube” : right → up → left → down
- Affichage coloré en console (compte à rebours, actions, statut).

## 📦 Installation
```bash
pip install pyautogui

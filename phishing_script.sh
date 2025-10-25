#!/bin/bash

# Installer les dépendances nécessaires
pkg install python

# Créer un serveur HTTP simple avec Python
python3 -m http.server 80

# Affichez l'URL de phishing
echo "Votre page de phishing est accessible à http://$(hostname -I | awk '{print $1}')"

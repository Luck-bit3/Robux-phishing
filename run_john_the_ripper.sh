#!/bin/bash

# Chemin vers le fichier de hachages
HASH_FILE="google_play_codes_hashes.txt"

# Exécution de JohnTheRipper avec le fichier de hachages
john --wordlist=google_play_codes.txt --format=Raw-MD5 --rules --fork=8 --status --status-interval=1 $HASH_FILE

# Boucle pour vérifier l'état de JohnTheRipper
while true; do
    # Vérifier l'état de JohnTheRipper
    STATUS=$(john --status $HASH_FILE)

    # Si un mot de passe est craqué, afficher les résultats et arrêter
    if echo "$STATUS" | grep -q "1/1"; then
        echo "Password cracked!"
        john --show --format=Raw-MD5 $HASH_FILE
        break
    fi

    # Attendre un court instant avant de vérifier à nouveau
    sleep 1
done

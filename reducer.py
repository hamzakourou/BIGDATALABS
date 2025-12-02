#!/usr/bin/env python
# reducer.py

from operator import itemgetter
import sys

current_word = None
current_count = 0
word = None

for line in sys.stdin:
    line = line.strip() # Supprimer les espaces de début et de fin [cite: 185]
    
    # Séparer les données en fonction de la tabulation fournie dans mapper.py [cite: 186]
    try:
        word, count = line.split('\t', 1)
    except ValueError:
        continue # Ignore la ligne si la séparation échoue

    # Convertir le compte (actuellement une chaîne) en entier [cite: 187, 189]
    try:
        count = int(count)
    except ValueError:
        # Ignorer/rejeter cette ligne si le compte n'est pas un nombre [cite: 190]
        continue

    # Hadoop trie la sortie de la map par clé (mot) avant de la passer au reducer [cite: 191]
    if current_word == word:
        current_count += count [cite: 194]
    else:
        if current_word:
            # Écrire le résultat dans STDOUT [cite: 196, 197]
            print('%s\t%s' % (current_word, current_count))
            
        current_count = count [cite: 198]
        current_word = word [cite: 199]

# Afficher le dernier mot [cite: 200]
if current_word == word:
    print('%s\t%s' % (current_word, current_count)) [cite: 202]
    
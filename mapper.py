#!/usr/bin/env python
# mapper.py

import sys
# L'entrée provient de l'entrée standard (STDIN)
for line in sys.stdin:
    # Nettoyer la ligne (supprimer les espaces de début et de fin)
    line = line.strip() 
    # Séparer la ligne en mots
    words = line.split() 
    
    for word in words:
        # Écrire les résultats dans la sortie standard (STDOUT)
        # Format de sortie : clé \t valeur (mot \t 1)
        print('%s\t%s' % (word, 1))
from collections import deque

def avancer(historique):
    """Avance dans l'historique, si possible."""
    assert isinstance(historique, dict), "L'historique doit être un dictionnaire."
    assert 'back' in historique and 'forward' in historique and 'current' in historique, \
        "L'historique doit contenir les clés 'back', 'forward', et 'current'."
    assert isinstance(historique['back'], deque), "historique['back'] doit être un deque."
    assert isinstance(historique['forward'], deque), "historique['forward'] doit être un deque."

    if historique['forward']:
        historique['back'].append(historique['current'])
        historique['current'] = historique['forward'].popleft()
    else:
        print("Aucune page suivante.")

    assert historique['current'] is not None, "La page actuelle ne doit pas être None."
    return historique

def reculer(historique):
    """Recule dans l'historique, si possible."""
    assert isinstance(historique, dict), "L'historique doit être un dictionnaire."
    assert 'back' in historique and 'forward' in historique and 'current' in historique, \
        "L'historique doit contenir les clés 'back', 'forward', et 'current'."
    assert isinstance(historique['back'], deque), "historique['back'] doit être un deque."
    assert isinstance(historique['forward'], deque), "historique['forward'] doit être un deque."

    if historique['back']:
        historique['forward'].appendleft(historique['current'])
        historique['current'] = historique['back'].pop()
    else:
        print("Aucune page précédente.")

    assert historique['current'] is not None, "La page actuelle ne doit pas être None."
    return historique

def nouvelle_url(historique, url):
    """Navigue vers une nouvelle URL, réinitialisant les pages suivantes."""
    assert isinstance(historique, dict), "L'historique doit être un dictionnaire."
    assert 'back' in historique and 'forward' in historique and 'current' in historique, \
        "L'historique doit contenir les clés 'back', 'forward', et 'current'."
    assert isinstance(historique['back'], deque), "historique['back'] doit être un deque."
    assert isinstance(historique['forward'], deque), "historique['forward'] doit être un deque."
    assert isinstance(url, str), "L'URL doit être une chaîne de caractères non vide."
    assert url, "L'URL ne doit pas être vide."

    historique['back'].append(historique['current'])
    historique['current'] = url
    historique['forward'] = deque()  # Réinitialise les pages suivantes

    assert historique['current'] == url, "La page actuelle doit être la nouvelle URL."
    return historique


historique = {
    "back": deque(['url_D3', 'url_D2', 'url_D1']),
    "current": "url_F",  # Page actuelle
    "forward": deque(['url_Z'])
}

print("Historique initial:", historique)


historique = reculer(historique)
print("Après reculer:", historique)

historique = reculer(historique)
print("Après reculer:", historique)

historique = nouvelle_url(historique, "url_G")
print("Après nouvelle_url:", historique)

historique = reculer(historique)
print("Après reculer:", historique)

historique = reculer(historique) 
print("Après reculer:", historique)

historique = avancer(historique)
print("Après avancer:", historique)

historique = avancer(historique)  
print("Après avancer:", historique)


historique = avancer(historique)  
historique = reculer(historique)  
historique = reculer(historique)  
historique = reculer(historique)

print("Tous les tests ont réussi!")

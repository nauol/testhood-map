# Calendrier de l'Avent

Calendrier de l'Avent en ligne : du 1er au 24 décembre, une porte s'ouvre chaque matin à 8 h (heure de Genève).

- `index.html` : la page (grille de 24 portes, ouverture, carte photo + texte).
- `d01.js` … `d24.js` : le contenu de chaque jour (photo + texte), **chiffré en AES-256-GCM** avec une clé différente par jour.

Les clés ne sont pas dans ce dépôt. Chaque clé est ajoutée à la page publiée le jour J à 8 h, par une tâche programmée. Avant ça, le contenu du jour est illisible, même en lisant le code.

## Ouverture automatique (GitHub Pages)
- `keys.js` contient les clés des portes déjà ouvertes, chiffrées avec le mot de passe.
- Le workflow `.github/workflows/portes.yml` tourne chaque matin de décembre et ajoute la clé du jour à partir du secret `AVENT_KEYS`.
- Les clés ne sont jamais écrites en clair dans le dépôt.

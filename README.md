# Dana_2024
```
GUERY Denez
ATOF Shaïn
Bocquene Lucas
Guillemot Corentin
```

## Projet Nominated Oscars

Dataset: [Oscars Nominés](https://www.kaggle.com/datasets/adycbn/oscar-international-feature-film-nominees)

## Description

### Transformation des données
Outilisation de l'outil tarql pour transformer les données en RDF
https://tarql.github.io/examples/
```
$ .\tarql\target\appassembler\bin\tarql oscars.sparql oscars_all.csv > oscars.ttl

```

Ou en utilisant le script python
```
$ python mapping.py
```


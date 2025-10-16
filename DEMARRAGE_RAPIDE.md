# 🚀 DÉMARRAGE RAPIDE - KEDRO WEATHER

## ⚡ En 3 étapes

### 1️⃣ Installation (déjà fait ✅)

```bash
pip install -e .
```

### 2️⃣ Exécution du pipeline

```bash
kedro run
```

### 3️⃣ Visualisation des résultats

```bash
python visualize_results.py
```

---

## 📊 Résultats attendus

Après l'exécution, vous devriez voir :

```
======================================================================
RÉSULTATS DU MODÈLE DE PRÉDICTION DE TEMPÉRATURE
======================================================================

📊 INFORMATIONS DU MODÈLE
----------------------------------------------------------------------
Type de modèle : LinearRegression
Features utilisées : ['humidity', 'windspeed']
Target : temperature

🔢 COEFFICIENTS DU MODÈLE
----------------------------------------------------------------------
  humidity        :   0.217765
  windspeed       :   0.478246
  Intercept       :  -4.918000

📈 MÉTRIQUES D'ENTRAÎNEMENT (Train Set)
----------------------------------------------------------------------
  MSE  (Mean Squared Error)       : 0.3560
  RMSE (Root Mean Squared Error)  : 0.5967
  MAE  (Mean Absolute Error)      : 0.4656
  R²   (Coefficient de détermination) : 0.7944

🎯 MÉTRIQUES DE TEST (Test Set)
----------------------------------------------------------------------
  MSE  (Mean Squared Error)       : 0.1265
  RMSE (Root Mean Squared Error)  : 0.3557
  MAE  (Mean Absolute Error)      : 0.3121
  R²   (Coefficient de détermination) : 0.8765

💡 INTERPRÉTATION
----------------------------------------------------------------------
  • Le modèle explique 87.65% de la variance de la température
  • L'erreur moyenne absolue est de 0.31°C
  • L'erreur quadratique moyenne est de 0.36°C

📝 ÉQUATION DU MODÈLE
----------------------------------------------------------------------
  temperature = -4.92 + 0.2178 × humidity + 0.4782 × windspeed
```

---

## 📁 Fichiers générés

Après l'exécution du pipeline, ces fichiers sont créés :

```
data/
├── 02_intermediate/
│   └── donnees_nettoyees.csv  ✅ Données nettoyées (30 lignes)
└── 04_models/
    ├── modele.pkl              ✅ Modèle LinearRegression entraîné
    └── metrics.pkl             ✅ Métriques de performance
```

---

## 🔍 Vérifier les résultats

### Voir les données nettoyées

```bash
# Windows
type data\02_intermediate\donnees_nettoyees.csv

# Linux/Mac
cat data/02_intermediate/donnees_nettoyees.csv
```

### Voir les logs du pipeline

Les logs sont affichés dans la console lors de l'exécution de `kedro run`.

---

## 🎨 Visualiser le pipeline (optionnel)

```bash
kedro viz
```

Ouvre une interface web interactive à l'adresse : http://127.0.0.1:4141

Vous verrez :
- 📊 Le graphe du pipeline
- 🔗 Les dépendances entre les nodes
- 📁 Les datasets utilisés
- ⚙️ Les paramètres configurés

---

## 🔧 Commandes utiles

### Exécuter un pipeline spécifique

```bash
# Pipeline de traitement des données uniquement
kedro run --pipeline data_processing

# Pipeline d'entraînement uniquement
kedro run --pipeline model_training
```

### Réexécuter à partir d'un node spécifique

```bash
# Réexécuter à partir du nettoyage
kedro run --from-nodes "clean_weather_data_node"

# Réexécuter uniquement l'entraînement
kedro run --from-nodes "train_model_node"
```

### Voir les datasets disponibles

```bash
kedro catalog list
```

### Voir les pipelines disponibles

```bash
kedro registry list
```

---

## 📚 Documentation disponible

| Fichier | Description |
|---------|-------------|
| `README.md` | Documentation principale |
| `TUTORIEL_COMPLET.md` | Guide pas à pas détaillé |
| `COMMANDES_UTILES.md` | Référence des commandes |
| `RESUME_PROJET.md` | Résumé des réalisations |
| `STRUCTURE_PROJET.md` | Structure du projet |
| `DEMARRAGE_RAPIDE.md` | Ce fichier |

---

## 🎯 Que fait le pipeline ?

### Étape 1 : Chargement des données
- Lit le fichier `data/01_raw/weather_data.csv`
- Affiche les informations de base (nombre de lignes, colonnes)

### Étape 2 : Nettoyage des données
- Convertit les colonnes `humidity` et `windspeed` en numérique
- Remplace les valeurs manquantes par la moyenne
- Sauvegarde dans `data/02_intermediate/donnees_nettoyees.csv`

### Étape 3 : Entraînement du modèle
- Charge les données nettoyées
- Split train/test (80/20)
- Entraîne un modèle de régression linéaire
- Calcule les métriques (MSE, RMSE, MAE, R²)
- Sauvegarde le modèle et les métriques

---

## 🐛 Dépannage

### Problème : `ModuleNotFoundError: No module named 'tp_kedro_weather'`

**Solution** :
```bash
pip install -e .
```

### Problème : `FileNotFoundError: weather_data.csv`

**Solution** : Vérifier que le fichier existe :
```bash
# Windows
dir data\01_raw\weather_data.csv

# Linux/Mac
ls -l data/01_raw/weather_data.csv
```

### Problème : Le pipeline ne s'exécute pas

**Solution** : Vérifier les logs pour voir l'erreur exacte :
```bash
kedro run --log-level DEBUG
```

---

## 💡 Prochaines étapes

### Pour apprendre
1. ✅ Lire `TUTORIEL_COMPLET.md` pour comprendre chaque étape
2. ✅ Consulter `COMMANDES_UTILES.md` pour les commandes avancées
3. ✅ Explorer le code dans `src/tp_kedro_weather/pipelines/`

### Pour modifier
1. 📝 Modifier les paramètres dans `conf/base/parameters.yml`
2. 🔧 Ajouter de nouvelles features au modèle
3. 📊 Créer de nouvelles visualisations

### Pour déployer
1. 🐳 Containeriser avec Docker
2. ☁️ Déployer sur le cloud
3. 🔄 Automatiser avec CI/CD

---

## 🎓 Concepts clés

| Concept | Description |
|---------|-------------|
| **Pipeline** | Séquence de transformations de données |
| **Node** | Fonction qui transforme des données |
| **Catalogue** | Configuration des datasets |
| **Paramètres** | Configuration externalisée |

---

## 📞 Besoin d'aide ?

1. 📖 Consulter la [documentation Kedro](https://docs.kedro.org)
2. 💬 Rejoindre le [Discord Kedro](https://discord.gg/kedro)
3. 🐛 Créer une [issue GitHub](https://github.com/kedro-org/kedro/issues)

---

## ✅ Checklist de démarrage

- [x] Installation des dépendances (`pip install -e .`)
- [ ] Exécution du pipeline (`kedro run`)
- [ ] Visualisation des résultats (`python visualize_results.py`)
- [ ] Exploration du code source
- [ ] Lecture de la documentation
- [ ] Modification des paramètres
- [ ] Création de votre propre pipeline

---

## 🎉 Félicitations !

Vous avez maintenant un projet Kedro complet et fonctionnel !

**Ce que vous avez appris** :
- ✅ Structurer un projet avec Kedro
- ✅ Créer des pipelines automatisés
- ✅ Gérer les données avec un catalogue
- ✅ Nettoyer des données avec valeurs manquantes
- ✅ Entraîner un modèle de Machine Learning
- ✅ Sauvegarder les résultats de manière reproductible

**Prêt à créer vos propres pipelines !** 🚀

---

**Projet** : TP Kedro Weather  
**Version** : 0.1  
**Date** : 2025-10-15  
**Statut** : ✅ Prêt à l'emploi


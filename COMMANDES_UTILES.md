# 🚀 COMMANDES UTILES - KEDRO

## 📦 Installation et configuration

```bash
# Installer Kedro
pip install kedro

# Créer un nouveau projet
kedro new --name mon_projet --tools none --example no

# Installer les dépendances du projet
cd mon_projet
pip install -e .
```

---

## ▶️ Exécution des pipelines

```bash
# Exécuter le pipeline par défaut
kedro run

# Exécuter un pipeline spécifique
kedro run --pipeline data_processing
kedro run --pipeline model_training

# Exécuter à partir d'un node spécifique
kedro run --from-nodes "clean_weather_data_node"

# Exécuter jusqu'à un node spécifique
kedro run --to-nodes "clean_weather_data_node"

# Exécuter uniquement certains nodes
kedro run --nodes "load_weather_data_node,clean_weather_data_node"

# Exécuter en mode asynchrone (plus rapide)
kedro run --async
```

---

## 📊 Visualisation

```bash
# Lancer Kedro Viz (interface web interactive)
kedro viz

# Lancer Kedro Viz sur un port spécifique
kedro viz --port 4142

# Générer un diagramme du pipeline
kedro viz --save-file pipeline.html
```

---

## 🔍 Inspection du projet

```bash
# Lister tous les pipelines
kedro registry list

# Afficher la structure du catalogue
kedro catalog list

# Afficher les détails d'un dataset
kedro catalog describe weather_data_raw

# Afficher les paramètres
kedro catalog list --pipeline data_processing
```

---

## 📓 Notebooks Jupyter

```bash
# Installer Jupyter
pip install jupyter

# Lancer Jupyter Notebook avec Kedro
kedro jupyter notebook

# Lancer JupyterLab avec Kedro
kedro jupyter lab

# Lancer IPython avec Kedro
kedro ipython
```

Dans un notebook Kedro, vous avez accès à :
- `catalog` : Le catalogue de données
- `context` : Le contexte du projet
- `pipelines` : Les pipelines enregistrés
- `session` : La session Kedro

---

## 🧪 Tests

```bash
# Exécuter tous les tests
pytest

# Exécuter les tests avec couverture
pytest --cov=src

# Exécuter un fichier de test spécifique
pytest tests/pipelines/test_data_processing.py

# Exécuter en mode verbose
pytest -v
```

---

## 📦 Packaging et déploiement

```bash
# Créer un package du projet
kedro package

# Créer une image Docker
kedro docker build

# Déployer sur Airflow
kedro airflow create

# Déployer sur AWS
kedro aws deploy
```

---

## 🔧 Gestion des données

```bash
# Créer un nouveau dataset dans le catalogue
# Éditer conf/base/catalog.yml

# Créer un nouveau pipeline
kedro pipeline create nom_du_pipeline

# Supprimer un pipeline
kedro pipeline delete nom_du_pipeline
```

---

## 📝 Logging et debugging

```bash
# Exécuter avec logs détaillés
kedro run --log-level DEBUG

# Exécuter avec logs minimaux
kedro run --log-level ERROR

# Sauvegarder les logs dans un fichier
kedro run > logs/pipeline.log 2>&1
```

---

## 🌐 Variables d'environnement

```bash
# Désactiver la télémétrie Kedro
export KEDRO_DISABLE_TELEMETRY=true

# Ou créer un fichier .telemetry
echo "consent: false" > .telemetry

# Utiliser un environnement spécifique
kedro run --env production
```

---

## 🔄 Gestion des versions

```bash
# Initialiser Git
git init
git add .
git commit -m "Initial commit"

# Créer une branche pour une nouvelle feature
git checkout -b feature/nouveau-pipeline

# Ignorer les données et modèles (déjà dans .gitignore)
# data/
# logs/
# *.pkl
```

---

## 📚 Documentation

```bash
# Générer la documentation du projet
kedro build-docs

# Ouvrir la documentation
kedro build-docs --open
```

---

## 🛠️ Commandes personnalisées (ce projet)

```bash
# Exécuter le pipeline complet
kedro run

# Visualiser les résultats
python visualize_results.py

# Vérifier les données nettoyées
cat data/02_intermediate/donnees_nettoyees.csv

# Vérifier la structure du projet
tree -L 3
```

---

## 💡 Astuces

### 1. Recharger le catalogue sans redémarrer

```python
# Dans un notebook Jupyter
catalog = context.catalog
catalog._load_data_catalog()
```

### 2. Accéder aux données dans un notebook

```python
# Charger un dataset
df = catalog.load("weather_data_raw")

# Sauvegarder un dataset
catalog.save("donnees_nettoyees", df_clean)
```

### 3. Exécuter un node manuellement

```python
from tp_kedro_weather.pipelines.data_processing.nodes import clean_weather_data

# Charger les données
df = catalog.load("weather_data_raw")
params = context.params["data_processing"]

# Exécuter le node
df_clean = clean_weather_data(df, params)
```

### 4. Déboguer un pipeline

```bash
# Exécuter avec pdb (debugger Python)
kedro run --runner=SequentialRunner

# Puis ajouter dans le code :
import pdb; pdb.set_trace()
```

---

## 🔗 Ressources utiles

- **Documentation officielle** : https://docs.kedro.org
- **GitHub** : https://github.com/kedro-org/kedro
- **Tutoriels** : https://docs.kedro.org/en/stable/tutorial/tutorial_template.html
- **Exemples** : https://github.com/kedro-org/kedro-examples
- **Discord** : https://discord.gg/kedro

---

## 📞 Support

Si vous rencontrez des problèmes :

1. Vérifier la documentation : https://docs.kedro.org
2. Chercher dans les issues GitHub : https://github.com/kedro-org/kedro/issues
3. Poser une question sur Discord : https://discord.gg/kedro
4. Créer une issue sur GitHub

---

**Dernière mise à jour** : 2025-10-15


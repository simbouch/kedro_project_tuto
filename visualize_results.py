"""Script pour visualiser les résultats du modèle."""
import pickle
import json

# Charger les métriques
with open('data/04_models/metrics.pkl', 'rb') as f:
    metrics = pickle.load(f)

# Charger le modèle
with open('data/04_models/modele.pkl', 'rb') as f:
    model = pickle.load(f)

print("=" * 70)
print("RÉSULTATS DU MODÈLE DE PRÉDICTION DE TEMPÉRATURE")
print("=" * 70)
print()

print("📊 INFORMATIONS DU MODÈLE")
print("-" * 70)
print(f"Type de modèle : {type(model).__name__}")
print(f"Features utilisées : {metrics['model_info']['features']}")
print(f"Target : {metrics['model_info']['target']}")
print()

print("🔢 COEFFICIENTS DU MODÈLE")
print("-" * 70)
for feature, coef in metrics['model_info']['coefficients'].items():
    print(f"  {feature:15s} : {coef:10.6f}")
print(f"  {'Intercept':15s} : {metrics['model_info']['intercept']:10.6f}")
print()

print("📈 MÉTRIQUES D'ENTRAÎNEMENT (Train Set)")
print("-" * 70)
print(f"  MSE  (Mean Squared Error)       : {metrics['train']['mse']:.4f}")
print(f"  RMSE (Root Mean Squared Error)  : {metrics['train']['rmse']:.4f}")
print(f"  MAE  (Mean Absolute Error)      : {metrics['train']['mae']:.4f}")
print(f"  R²   (Coefficient de détermination) : {metrics['train']['r2']:.4f}")
print()

print("🎯 MÉTRIQUES DE TEST (Test Set)")
print("-" * 70)
print(f"  MSE  (Mean Squared Error)       : {metrics['test']['mse']:.4f}")
print(f"  RMSE (Root Mean Squared Error)  : {metrics['test']['rmse']:.4f}")
print(f"  MAE  (Mean Absolute Error)      : {metrics['test']['mae']:.4f}")
print(f"  R²   (Coefficient de détermination) : {metrics['test']['r2']:.4f}")
print()

print("💡 INTERPRÉTATION")
print("-" * 70)
print(f"  • Le modèle explique {metrics['test']['r2']*100:.2f}% de la variance de la température")
print(f"  • L'erreur moyenne absolue est de {metrics['test']['mae']:.2f}°C")
print(f"  • L'erreur quadratique moyenne est de {metrics['test']['rmse']:.2f}°C")
print()

print("📝 ÉQUATION DU MODÈLE")
print("-" * 70)
humidity_coef = metrics['model_info']['coefficients']['humidity']
windspeed_coef = metrics['model_info']['coefficients']['windspeed']
intercept = metrics['model_info']['intercept']
print(f"  temperature = {intercept:.2f} + {humidity_coef:.4f} × humidity + {windspeed_coef:.4f} × windspeed")
print()

print("=" * 70)
print("✅ PIPELINE KEDRO TERMINÉ AVEC SUCCÈS !")
print("=" * 70)
print()
print("📁 Fichiers générés :")
print("  • data/02_intermediate/donnees_nettoyees.csv - Données nettoyées")
print("  • data/04_models/modele.pkl - Modèle entraîné")
print("  • data/04_models/metrics.pkl - Métriques du modèle")
print()


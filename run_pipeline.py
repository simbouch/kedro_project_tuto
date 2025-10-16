"""Script pour exécuter le pipeline Kedro."""
from kedro.framework.session import KedroSession
from kedro.framework.project import configure_project
from pathlib import Path

# Configurer le projet
package_name = "tp_kedro_weather"
configure_project(package_name)

# Exécuter le pipeline
with KedroSession.create(package_name) as session:
    print("=" * 70)
    print("EXÉCUTION DU PIPELINE KEDRO WEATHER")
    print("=" * 70)
    session.run()
    print("=" * 70)
    print("PIPELINE TERMINÉ AVEC SUCCÈS!")
    print("=" * 70)


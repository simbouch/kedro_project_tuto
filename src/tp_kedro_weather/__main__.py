"""Application entry point."""
from pathlib import Path
from kedro.framework.project import configure_project
from kedro.framework.session import KedroSession


def main():
    """Run the Kedro project."""
    package_name = Path(__file__).parent.name
    configure_project(package_name)
    
    with KedroSession.create(package_name) as session:
        session.run()


if __name__ == "__main__":
    main()


"""Render build bootstrap for KrishiConnect backend.

Generated artifacts such as SQLite DBs and model pickles are intentionally
ignored in Git, so Render needs to create them during the build.
"""

from database import migrate_db
from import_data import import_districts_and_crops, import_disease_product_mapping, verify_import
from import_syngenta import import_syngenta


def main():
    from database import init_db

    print("[BUILD] Initializing database")
    init_db()

    print("[BUILD] Importing base district/crop/product data")
    import_districts_and_crops()
    import_disease_product_mapping()
    migrate_db()
    verify_import()

    print("[BUILD] Importing Syngenta network data")
    import_syngenta()

    print("[BUILD] Training disease model")
    import train_model  # noqa: F401 - script trains and writes the model on import.

    print("[BUILD] Render backend bootstrap complete")


if __name__ == "__main__":
    main()

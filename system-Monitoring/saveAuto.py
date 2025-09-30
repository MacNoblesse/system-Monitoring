import tarfile
import os
import logging
from pathlib import Path
from datetime import datetime
import psutil

# Config logging
logging.basicConfig(
    filename="monitoring.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

class Sauvegarde:
    def __init__(self, chemin=None):
        self.chemin = Path(chemin) if chemin else Path.cwd()
        self.disk = psutil.disk_usage("/")

    def compress(self, dossier, archive):
        try:
            with tarfile.open(archive, "w:gz") as tar:
                tar.add(dossier, arcname=os.path.basename(dossier))
            logging.info(f"{dossier} compressé en {archive}")
        except Exception as e:
            logging.error(f"Erreur lors de la compression : {e}")

    def saveFolder(self):
        try:
            taille_totale = sum(f.stat().st_size for f in self.chemin.rglob("*") if f.is_file())
            if taille_totale > self.disk.free:
                logging.warning("Pas assez d'espace disque pour la sauvegarde.")
                return

            archive = f"{self.chemin.name}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.tar.gz"
            self.compress(self.chemin, archive)
        except Exception as e:
            logging.error(f"Erreur lors de la sauvegarde : {e}")

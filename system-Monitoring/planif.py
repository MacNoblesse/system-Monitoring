import schedule
import time
import logging
from saveAuto import Sauvegarde

# Config logging
logging.basicConfig(
    filename="monitoring.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

class Planification:
    def __init__(self):
        self.saver = Sauvegarde()

    def SauvegardeAutoPlanif(self, intervalle=30):
        try:
            schedule.every(intervalle).minutes.do(self.saver.saveFolder)
            logging.info(f"Tâche planifiée toutes les {intervalle} minutes.")
            
            while True:
                schedule.run_pending()
                time.sleep(1)
        except Exception as e:
            logging.error(f"Erreur lors de la planification : {e}")

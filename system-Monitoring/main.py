import logging
from manageProcess import ManageProcess
from saveAuto import Sauvegarde
from planif import Planification

# Config logging
logging.basicConfig(
    filename="monitoring.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

class Main:
    def __init__(self):
        self.manager = ManageProcess()
        self.saver = Sauvegarde()
        self.planif = Planification()

    def runner(self):
        logging.info("=== Démarrage du monitoring ===")

        # Vérification des processus
        self.manager.lister_processus()
        try:
            choix = input("Voulez-vous tuer un processus ? (o/n) : ")
            if choix.lower() == "o":
                pid = int(input("Entrez le PID : "))
                self.manager.kill_process(pid)
        except Exception as e:
            logging.error(f"Erreur lors de la saisie utilisateur : {e}")

        # Sauvegarde immediate
        self.saver.saveFolder()

        # Planification automatique
        logging.info("Activation de la planification (30min)")
        self.planif.SauvegardeAutoPlanif()

if __name__ == "__main__":
    lancement = Main()
    lancement.runner()

import psutil
import logging, time
from datetime import datetime

# Config logging
logging.basicConfig(
    filename="monitoring.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

class ManageProcess:
    def lister_processus(self, n=10):
       
        for p in psutil.process_iter():
            try:
                p.cpu_percent(interval=None)  # "reset" du compteur CPU
            except psutil.NoSuchProcess:
                continue

        time.sleep(1)

        listeProcessus = []
        for p in psutil.process_iter(['pid', 'name', 'cpu_percent', 'memory_info']):
            try:
                ram_process = p.info['memory_info'].rss / (1024**2)  # en Mo
                listeProcessus.append({
                    "pid": p.info['pid'],
                    "name": p.info['name'],
                    "cpu": p.info['cpu_percent'],
                    "ram": ram_process
                })
            except psutil.NoSuchProcess:
                continue

        # Tri par CPU décroissant
        sortedList = sorted(listeProcessus, key=lambda p: p["cpu"], reverse=True)[:n]

        print("=== Processus a forte consommation de CPU : ===")
        for p in sortedList:
            print(f"{p['pid']}\t {p['name']}\t {p['cpu']}% CPU\t {p['ram']:.2f} Mo RAM")
            logging.info(f"{p['pid']} {p['name']} {p['cpu']}% CPU {p['ram']:.2f} Mo RAM")

            # Alerte si surconsommation
            if p['cpu'] > 70 or p['ram'] > 300:
                logging.warning(f"Processus gourmand detecte : {p}")
                print(f"⚠️ Attention {p['name']} consomme trop de ressources !")

        return sortedList
    
    def kill_process(self, pid):
        try:
            proc = psutil.Process(pid)
            proc.terminate()
            proc.wait(timeout=3)
            logging.info(f"Le processus {pid} s'est termine avec succes")
            print(f"le processus {pid} est bien termine")
        except psutil.NoSuchProcess:
            logging.error(f"Aucun processus trouve avec le PID {pid}")
            print(f"Aucun processus trouve avec le PID {pid}")
        except psutil.AccessDenied:
            logging.error("L'action n'est pas autorise. Passez en root ou utilisez sudo")
            print("L'action n'est pas autorise. Passez en root ou utilisez sudo")
        except Exception as e:
            logging.error(f"Une erreur est survenu lors de l'operation : {e}")
            print(f"Erreur lors de l'operation: {e}")

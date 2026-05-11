
import json


class DataExporter:
    def __init__(self,logger):
        self.logger = logger
        
        
    def save_json(self, data: dict):
        """"
        Enregistre les données dans un fichier JSON.
        Args:
            data (dict): Le dictionnaire de données à enregistrer.
        """
        
        try:
            with open("resultats.json", "w", encoding="utf-8") as f:
                self.logger.info("Exportation des données en cours...")
                json.dump(data, f, indent=4,ensure_ascii=False)
                self.logger.info("Données exportées avec succès dans resultats.json")
        except Exception as e:
            self.logger.error(f"Error exporting data to JSON: {str(e)}")
            raise e
            
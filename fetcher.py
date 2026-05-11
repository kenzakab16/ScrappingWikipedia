
import requests

class WikipediaFetcher:
    
    def __init__(self,logger):
        self.logger = logger
        
    def get_html(self,url:str) -> str | None:
        """ 
        Télécharge le contenu HTML d'une page.

        Args:
            url (str): L'URL cible.
            
        Returns:
            str | None: Le contenu de la page en texte, ou None si une erreur survient.
        """
        
        # On définit une identité pour le script
        headers = {
            "User-Agent": "MonProjetEtudiant/1.0 "
        }
        self.logger.info(f"Tentative de récupération de l'URL : {url}")
        
        try:
            response = requests.get(url, headers=headers, timeout=10)
            response.raise_for_status()
            self.logger.info(f"Page téléchargée avec succès : {url}")
            return response.text
        except Exception as e:
            self.logger.error(f"Error fetching URL: {url} - {str(e)}")
            return None
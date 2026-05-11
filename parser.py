
from urllib.parse import urljoin
import re

class WikipediaParser:
    def __init__(self,logger):
        self.logger = logger
        
        # -------------------------
        # Extraction des années
        # -------------------------
        
    def extract_years(self,text:str) ->list[str]:
        """
        extrait les années d'un texte donné en utilisant une expression régulière.

        Args:
            text (str): Le texte à analyser pour extraire les années.

        Returns:
            list[str]: Une liste d'années extraites du texte.
        """
        self.logger.info("Extraction des années en cours...")
        years = re.findall(r'\b(?:1|2)\d{3}\b',text)
        self.logger.info(f"Années extraites : {years}")
        return years
    
    
        # -------------------------
        # Extraction des URLs
        # -------------------------
     
    def extract_urls(self,text:str, base_url:str)->list[str]:
       
        """
        extrait les URLs d'un texte donné en utilisant une expression régulière et les convertit en URLs complètes.         
       
        Args: 
            text (str): Le texte à analyser pour extraire les URLs.
            base_url (str): L'URL de base à utiliser pour convertir les URLs relatives en URLs complètes.   
        Returns:
            list[str]: Une liste d'URLs extraites du texte.
        """
        
        self.logger.info("Extraction des URLs en cours...")
        urls = re.findall(r'href=[\'"]?([^\'" >]+)', text)
        
        full_urls = [urljoin(base_url, url) for url in urls]
        full_urls = list(set(full_urls))
        self.logger.info(f"URLs extraites : {full_urls}")
        return full_urls
        
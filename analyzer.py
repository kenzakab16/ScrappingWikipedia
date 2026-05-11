
from collections import Counter

class WikipediaAnalyzer:
    def __init__(self,logger):
        self.logger = logger
        
    def analyze_years(self,years: list[str])-> tuple[list[int], dict[int, int]]:
        """
         Cette méthode convertit les années en entiers, filtre les années valides (entre 1000 et 2100), trie les années, et compte la fréquence de chaque année.

        Args:
            years (list[str]): liste de chaînes de caractères représentant des années extraites d'un texte.

        Returns:
            tuple[list[int], dict[int, int]]: la liste des années traitées ET le dictionnaire des stats de fréquence des années.
        """
        try:
            self.logger.info("Analyse des années en cours...")
            years_int = list(map(int, years))
            years_int = [year for year in years_int if 1000 <= year <= 2100]
            self.logger.info(f"Années valides : {years_int}")
            years_int.sort()
            year_counts = Counter(years_int)
            self.logger.info(f"Fréquence des années : {year_counts}")
            return years_int, year_counts
        except Exception as e:
            self.logger.error(f"Error analyzing years: {str(e)}")
            return [], {}       
       
        
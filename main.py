from logger_config import get_logger
from fetcher import WikipediaFetcher
from analyzer import WikipediaAnalyzer
from parser import WikipediaParser
from exporter import DataExporter


def main():
    logger = get_logger()
    url = "https://fr.wikipedia.org/wiki/Intelligence_artificielle"
    try:
        logger.info("Démarrage du projet de scrapping Wikipedia...")
        
        fetcher = WikipediaFetcher(logger)
        html_content = fetcher.get_html(url)
        
        if html_content:
            parser = WikipediaParser(logger)
            raws_years = parser.extract_years(html_content)
            urls = parser.extract_urls(html_content, url)
            analyzer = WikipediaAnalyzer(logger)
            sorted_years,stats = analyzer.analyze_years(raws_years)
            data_to_save = {
                "années_triées": sorted_years,
                "statistiques": stats,
                "liens_extraits": urls
            }
            exporter = DataExporter(logger)
            exporter.save_json(data_to_save)
        else:
            logger.error("Failed to retrieve HTML content.")
    except Exception as e:
        logger.error(f"An error occurred in the main function: {str(e)}")
   


if __name__ == "__main__":
    main()
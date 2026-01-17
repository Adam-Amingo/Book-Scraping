import re
import logging
from bs4 import BeautifulSoup
from locators.all_books_page import AllBooksPageLocators
from parsers.book_parser import BookParser


logger = logging.getLogger('scraping.all_books_page')

class AllBooksPage:
    def __init__(self , page):
        logger.debug("Parsing page content with BeautifulSoup HTML parser")
        self.soup = BeautifulSoup(page, 'html.parser')

    @property
    def books(self):
        logger.debug(f'Finding all boooks in the page using `{AllBooksPageLocators.BOOKS}`')
        return [BookParser(e) for e in self.soup.select(AllBooksPageLocators.BOOKS)]

    @property
    def page_count(self):
        logger.debug('Finding all number of catalogue pages available')
        content = self.soup.select_one(AllBooksPageLocators.PGER_LOCATOR).string
        content = content.strip()
        logger.info(f'Found number of catalogue available: `{content}`.')
        pattern = r'page [0-9]+ of ([0-9]+)'
        matcher = re.search(pattern , content , re.IGNORECASE)
        pages = int(matcher.group(1))
        logger.debug(f'Extracted number of pages as integer: `{pages}`.')
        return pages


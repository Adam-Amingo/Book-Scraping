import re
import logging
from locators.book_locators import BookLocator



logger = logging.getLogger('scraping.book_parser')
class BookParser:
    """
    A classs to take an html page and find properties of an item
    """
    RATINGS = {
        'One': 1,
        'Two' : 2 ,
        'Three' : 3 ,
        'Four' : 4,
        'Five': 5
    }

    def __init__(self , parent):
        logger.debug(F'New book parser created from `{parent}')
        self.parent = parent


    def __repr__(self):
        return f"<Book {self.name} , ${self.price} ({self.rating} stars) >"
    @property
    def name(self):
        logger.debug('Finding the book name....')
        locator = BookLocator.NAME_LOCATOR
        item_link = self.parent.select_one(locator)
        item_name = item_link.attrs['title']
        logger.debug(f'Found the book name , `{item_name}')
        return item_name

    @property
    def item_link(self):
        logger.debug('Finding the book link....')
        locator = BookLocator.LINK_LOCATOR
        item_link = self.parent.select_one(locator)
        item_href = item_link.attrs['href']
        logger.debug(f'Found the book link , `{item_href}')
        return item_href

    @property
    def price(self):
        logger.debug('Finding the book price....')
        locator = BookLocator.PRICE_LOCATOR
        item_price = self.parent.select_one(locator).string

        pattern = r'[£$]([0-9]+\.[0-9]+)'
        matcher = re.search(pattern , item_price)
        float_price = float(matcher.group(1))
        logger.debug(f'Found the book price , `{float_price}')
        return float_price

    @property
    def rating(self):
        logger.debug('Finding the book rating....')
        locator = BookLocator.RATING_LOCATOR
        star_rating_tag = self.parent.select_one(locator)
        
        classes = star_rating_tag.attrs['class']
        #  #['star-rating' , 'Three']
        rating_class = [r for r in classes if r != 'star-rating']
        # ##rating_classes = filter(lambda x : x != 'star-rating' , classes)
        rating_number = BookParser.RATINGS.get(rating_class[0])
        logger.debug(f'Found the book rating , `{rating_number}')
        return rating_number


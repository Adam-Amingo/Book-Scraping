import logging
from app import books


logger = logging.getLogger('scraping.menu')
USER_CHOICE = """Enter one of the following

- 'b' to look at 5-star books
- 'c' to look at the cheapest books
- 'n' just get the next available book on the catalogue
- 'q' to exit

"""

BOOK_GENERATOR = (book for book in books)


def prompt_book():
    logger.info('Finding the best books by rating')
    five_star_books = sorted(books , key=lambda x:x.rating * -1)[:10]
    print('########## FIVE STAR BOOKS ############')
    for book in five_star_books:
        
        print(book)

def cheapest_books():
    logger.info('Finding best book prices....')
    cheap_books = sorted(books , key=lambda x :x.price)
    print('##########  CHEAPEST BOOKS ############')
    for book in cheap_books:
        
        print(book)

def next_books():
    try:
        print("###NEXT BOOK ###")
        print(next(BOOK_GENERATOR))
    except StopIteration:
        print("----- No More Books")



user_choices = {
    'b':prompt_book,
    'c':cheapest_books,
    'n':next_books
}


def menu():
    user_input = input(USER_CHOICE)

    while user_input != 'q':

        if user_input in ('b' , 'c' , 'n'):
            user_choices[user_input]()
        else:
            print("UNKOWN COMMAND")

        user_input = input(USER_CHOICE)
    
    logger.debug('Terminating program....')


menu() 


# def print_best_books():
#     best_book = sorted(books , key=lambda x : (x.rating * -1 , x.price))[:10]
#     for book in best_book:
#         print(book)

# def print_cheapest_books():
#     cheapest_books = sorted(books , key=lambda x : x.price)[:10]
#     for book in cheapest_books:
#         print(book)

# print_best_books()
# print('###################### \n ##########################')
# print_cheapest_books()
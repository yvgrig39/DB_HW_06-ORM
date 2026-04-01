import sqlalchemy
from sqlalchemy.orm import sessionmaker
from models import create_tables, Publisher, Book, Shop, Stock, Sale


DSN = "postgresql://postgres:postgres@localhost:5432/books_db"

engine = sqlalchemy.create_engine(DSN)

create_tables(engine)

Session = sessionmaker(bind=engine)
session = Session()


def find_sales(publisher_input):
    query = session.query(
        Book.title,
        Shop.name,
        Sale.price,
        Sale.date_sale
    ).join(Stock, Stock.id_book == Book.id) \
        .join(Shop, Stock.id_shop == Shop.id) \
        .join(Sale, Sale.id_stock == Stock.id) \
        .join(Publisher, Book.id_publisher == Publisher.id)

    if publisher_input.isdigit():
        query = query.filter(Publisher.id == int(publisher_input))
    else:
        query = query.filter(Publisher.name == publisher_input)

    result = query.all()

    for title, shop, price, date in result:
        print(f"{title} | {shop} | {price} | {date}")


# ввод пользователя
publisher = input("Введите имя или id издателя: ")

find_sales(publisher)

session.close()
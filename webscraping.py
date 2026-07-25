from bs4 import BeautifulSoup
import requests

html_text = requests.get('https://books.toscrape.com/').text
soup = BeautifulSoup(html_text,'lxml')
book = soup.find('li', class_='col-xs-6 col-sm-4 col-md-3 col-lg-3')
book_name = book.find('h3').find('a').get('title')
book_details = book.find('div', class_='product_price')
book_price = book_details.find('p',class_='price_color').text
book_stock = book_details.find('p', class_= 'instock availability').text.replace(' ','')
print(book_price)
print(f"{book_name}({book_price}):{book_stock}")
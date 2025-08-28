# Enter the title, author, and pages of each book.
# End with a blank title.
# Title: To Kill a Mockingbird
# Author: Harper Lee
# Pages: 281
# Title: Beloved
# Author: Toni Morrison
# Pages: 324
# Title: Jane Eyre
# Author: Charlotte Bronte
# Pages: 536
# Title: Shirley
# Author: Charlotte Bronte
# Pages: 572
# Title:
# Enter an author to report on.
# Author: Charlotte Bronte
# You have read 2 books by Charlotte Bronte.
# You have read 1108 pages by Charlotte Bronte.


def get_book(books):
    while True:
        title = input("Title: ")
        if title == '':
            break
        author = input("Author: ")
        pages = int(input("Pages: "))
        book = (title, author, pages)
        books.append(book)

    return books


def report_book(books):
    print("Enter an author to report on.")
    prompt = input("Author: ")
    count, pages = 0, 0
    for book in books:
        if prompt == book[1]:
            count += 1
            pages += book[2]

    print(f"You have read {count} books by {prompt}.")
    print(f"You have read {pages} pages by {prompt}.")


def main():
    print('Enter the title, author, and pages of each book.')
    print('End with a blank title.')
    books = []
    get_book(books)
    report_book(books)


if __name__ == '__main__':
    main()

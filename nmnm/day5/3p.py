
books = {}
issued_books = []
authors = set()

while True:
    print("\n--- LIBRARY MANAGEMENT SYSTEM ---")
    print("1. Add Book")
    print("2. Search Book")
    print("3. Issue Book")
    print("4. Return Book")
    print("5. Display Available Books")
    print("6. Display Issued Books")
    print("7. Display Authors")
    print("8. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        book_id = input("Enter book ID: ")

        if book_id in books:
            print("Book ID already exists!")

        else:
            title = input("Enter book title: ")
            author = input("Enter author name: ")

            title = title.strip().title()
            author = author.strip().title()

            books[book_id] = {
                "title": title,
                "author": author,
                "status": "Available"
            }

            authors.add(author)

            print("Book added successfully!")

    elif choice == 2:
        search = input("Enter part of book title: ")
        search = search.strip().lower()

        found = False

        for book_id in books:
            if search in books[book_id]["title"].lower():
                print("Book ID:", book_id)
                print("Title:", books[book_id]["title"])
                print("Author:", books[book_id]["author"])
                print("Status:", books[book_id]["status"])
                found = True

        if not found:
            print("Book not found!")

    elif choice == 3:
        book_id = input("Enter book ID to issue: ")

        if book_id in books:
            if books[book_id]["status"] == "Available":
                books[book_id]["status"] = "Issued"

                issued_books.append(
                    books[book_id]["title"]
                )

                print("Book issued successfully!")
            else:
                print("Book already issued!")
        else:
            print("Book not found!")

    elif choice == 4:
        book_id = input("Enter book ID to return: ")

        if book_id in books:
            if books[book_id]["status"] == "Issued":
                books[book_id]["status"] = "Available"

                title = books[book_id]["title"]

                issued_books.remove(title)

                print("Book returned successfully!")
            else:
                print("Book is already available!")
        else:
            print("Book not found!")

    elif choice == 5:
        print("\nAvailable Books:")

        for book_id in books:
            if books[book_id]["status"] == "Available":
                print(book_id, ":", books[book_id]["title"])

    elif choice == 6:
        print("Issued Books:", issued_books)

    elif choice == 7:
        print("Authors:", sorted(authors))

    elif choice == 8:
        print("Thank you!")
        break

    else:
        print("Invalid choice!")

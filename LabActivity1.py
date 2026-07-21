def check_borrowing(overdue_books, status):
    # Priority: overdue books muna
    if overdue_books == "yes":
        return "Not allowed: overdue books"
    elif status == "suspended":
        return "Not allowed: suspended account"
    else:
        return "Borrowing allowed"


allowed_students = 0

while True:
    name = input("Enter student name (type 'exit' to stop): ")

    if name.lower() == "exit":
        break

    overdue_books = input("Do you have overdue books? (yes/no): ").lower()
    status = input("Enter your status (active/suspended): ").lower()

    result = check_borrowing(overdue_books, status)

    if result == "Borrowing allowed":
        books = int(input("How many books do you want to borrow? "))

        if books <= 0:
            print("Invalid input. You must borrow at least 1 book.")
        elif books > 3:
            print("You can only borrow up to 3 books.")
            print("Borrowing approved for 3 books.")
            allowed_students += 1
        else:
            print(f"Borrowing approved for {books} book(s).")
            allowed_students += 1
    else:
        print(result)

    print("-" * 30)

print("Library session ended.")
print("Total students allowed to borrow:", allowed_students)

# Question 6
# Answer: For example, Kapag nag-type si student ng "Yes" imbes na "yes", o "Active" imbes na "active", baka hindi ito ma-recognize ng program dahil sa case sensitivity. Para maiwasan ito, dapat gamitin ni Aliah ang .lower() para gawing lowercase lahat ng input bago i-check ang conditions. Sa ganitong paraan, gagana pa rin ang program kahit iba ang capitalization ng user.

# Question 7
# Answer: Dapat unahin ang pag-check ng overdue books kasi ayon sa rules kapag may overdue books ang student hindi siya pwedeng manghiram kahit active pa ang status niya. Mas priority ang rule na ito keysa sa status. Kapag status ang unang chineck, puwedeng ma-approve ang isang active student kahit may overdue books na mali ayon sa library rules.

# Question 8
# Answer: Kapag 0 books ang gustong hiramin ng student, dapat itong i-consider na invalid input. Wala naman kasing actual na borrowing na mangyayari kung zero ang books. Mas okay na magpakita ang program ng error message at sabihin na kailangan muna mag-borrow ng atleast isang book.

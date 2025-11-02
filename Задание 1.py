documents = [
 {'type': 'passport', 'number': '2207 876234', 'name': 'Василий Гупкин'},
 {'type': 'invoice', 'number': '11-2', 'name': 'Геннадий Покемонов'},
 {'type': 'insurance', 'number': '10006', 'name': 'Аристарх Павлов'}
]

def print_document(number):
    doc_found = False
    for doc in documents:
        if doc['number'] == number:
            print("Результат:")
            print(f"Владелец документа: {doc['name']}")
            doc_found = True
    if not doc_found:
        print("Документ не найден")


def quit_program():
    exit(0)

while True:
    command = input("Введите команду:\n")

    match command:
        case 'p':
            document_number = input("Введите номер документа:\n")
            print_document(document_number)
            print()
        case 'q':
            quit_program()
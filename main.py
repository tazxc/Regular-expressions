
import csv
import re
from pprint import pprint


with open("phonebook_raw.csv", encoding="utf-8") as f:
    rows = csv.reader(f, delimiter=",")
    contacts_list = list(rows)



for contact in contacts_list[1:]:
    fio = " ".join(contact[:3]).split()

    contact[:3] = fio[:3]

    
    while len(contact) < 7:
        contact.append("")



def normalize_phone(phone):
    if not phone:
        return phone

    
    extension = re.search(
        r'(?:доб\.?|доп\.?|ext\.?)\s*(\d+)',
        phone,
        re.IGNORECASE
    )

    extension_number = extension.group(1) if extension else None

    
    main_phone = re.sub(
        r'(?:доб\.?|доп\.?|ext\.?)\s*\d+',
        '',
        phone,
        flags=re.IGNORECASE
    )

    
    digits = re.sub(r'\D', '', main_phone)

    
    if len(digits) == 11 and digits[0] in ('7', '8'):
        digits = digits[1:]

    
    if len(digits) == 10:
        result = (
            f"+7({digits[:3]})"
            f"{digits[3:6]}-"
            f"{digits[6:8]}-"
            f"{digits[8:10]}"
        )

        if extension_number:
            result += f" доб.{extension_number}"

        return result

    return phone


for contact in contacts_list[1:]:
    contact[5] = normalize_phone(contact[5])



unique_contacts = {}

for contact in contacts_list[1:]:
    
    key = (contact[0], contact[1])

    if key not in unique_contacts:
        unique_contacts[key] = contact
    else:
        existing_contact = unique_contacts[key]

        
        for i in range(len(contact)):
            if not existing_contact[i] and contact[i]:
                existing_contact[i] = contact[i]



contacts_list = [contacts_list[0]] + list(unique_contacts.values())

pprint(contacts_list)



with open("phonebook.csv", "w", encoding="utf-8", newline="") as f:
    datawriter = csv.writer(f, delimiter=",")
    datawriter.writerows(contacts_list)

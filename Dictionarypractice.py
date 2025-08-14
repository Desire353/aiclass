contact_book={}

contact_book["Emma"]="75r-65-657-7575"
contact_book["Eric"]="85638485-65-46"
contact_book["Desire"]="48-23-895-658"

for iterm in contact_book.keys():
    print(iterm)

for phone_numbers in contact_book.values():
    print(phone_numbers)

for iterm,phone_number in contact_book.items():
    print(f'{iterm}: {phone_numbers}')
    


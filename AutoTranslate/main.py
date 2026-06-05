import goslate
insert_text = input("Enter the text to translate: ")
new_gs = goslate.Goslate()
new_gs.translate(insert_text, 'id')
print(new_gs.translate(insert_text, 'id'))
Con_tact=[]
Con_tact.append("Zeeshan-888XXXXX147")
Con_tact.append("Farhan-97944XXX423")
search=input("Enter contact name")
found=False
for Cons in Con_tact:
    if search in Cons:
      print("Contact Found")
      print(Cons)
      found=True
      break
if found==False:
       print("Contact not Found")
       choice=input("Do you want to add contact to the contact book (yes/no) :")
       if choice.lower()=="yes":
          New_Contact=input("Enter new contact to be added to contact book")
          Con_tact.append(New_Contact)
          print("Updated contact list is as follows : ")
          for Cons in Con_tact:
             print(Cons)
else:
          print("EXiting")



def show_meno():

	print("TO DO LIST CAMPING")

def display_of_camping_equipment():
	print('''
	1-Tent
	2-Sleeping bag
	3-Backpack  ''')

def add_more():
	text = input("pl enter name vasile >> \n")
	return number,text
todolist=[]
number=0

while True:
	show_meno()
	display_of_camping_equipment()
	while True:

		more = int(input("1_more\n2_exit\n>>\n"))
		if more==1:
			number+=1
			todolist.append(add_more())
		elif more==2:
			break
	print("vasayel camp man ")
	print(todolist)
	break

	



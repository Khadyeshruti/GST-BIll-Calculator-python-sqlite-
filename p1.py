from tkinter import *
from tkinter import messagebox
from sqlite3 import *
from datetime import datetime
import os


def generate():

	name=ent_name.get()
	if name=="":
		messagebox.showerror("name error","u did not enter name value")
		ent_name.focus()
		return
		
	
	base_value=ent_price.get()
	if base_value=="":
		messagebox.showerror("value error","u did not enter base value")
		ent_price.focus()
		return

	gst_rate=ent_gst.get()
	if gst_rate=="":
		messagebox.showerror("value error","u did not enter GST rate")
		ent_gst.focus()
		return
	
	try:
		base_value=float(base_value)
		gst_rate=float(gst_rate)
	except ValueError:
		messagebox.showerror("Value Error","Please enter numric value only.")
		return

	gst_value=(gst_rate/100) * base_value
	total_value=base_value + gst_value
	current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

	bill_number = 1
	while os.path.exists(f"bill{bill_number}.txt"):
		bill_number += 1
	file_name = f"bill{bill_number}.txt"

	
	

	con=None
	try:
		con=connect("gst.db")
		sql="insert into student(name, base_price, gst_rate) values(?,?,?)"
		cursor=con.cursor()
		cursor.execute(sql, (name, base_value, gst_rate))
		con.commit()
		messagebox.showinfo("Success","Value saved successfully")
		ent_price.delete(0,END)	
		ent_gst.delete(0,END)
		ent_name.delete(0,END)
		ent_name.focus()


		#file_name=f"results_{base_value}_{gst_rate}.txt"
		with open(file_name,"w") as file:
			file.write(f"Product Name: {name}\n")
			file.write(f"Total Value: {total_value}\n")
			file.write(f"Date & Time: {current_time}\n")
			
	except Exception as e:
		con.rollback()
		messagebox.showerror("issue",e)
	finally:
		if con is not None:
			con.close()



root=Tk()
root.title("GUI Calculator")
root.geometry("1100x600+200+40")
f=("cambria",30,"bold")


lab_name=Label(root,text="Enter product name",font=f)
ent_name=Entry(root,font=f)
lab_price=Label(root,text="Enter product based price",font=f)
ent_price=Entry(root,font=f)
lab_gst=Label(root,text="Enter GST %",font=f)
ent_gst=Entry(root,font=f)
btn_generate=Button(root,text="Generate Bill",font=f,command=generate)
lab_name.pack(pady=10)
ent_name.pack(pady=10)
lab_price.pack(pady=10)
ent_price.pack(pady=10)
lab_gst.pack(pady=10)
ent_gst.pack(pady=10)
btn_generate.pack(pady=10)

root.mainloop()
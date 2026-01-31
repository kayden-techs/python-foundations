name = "The Flash"
user = "Kayden"
base_price = 15
age = 21
seat_type = "Gold"
show_time = "Evening 4pm GMT"
if age > 17:
   print ("user is elegible to purchase ticket")

if age >= 21:
   print ("user is elegible for evening show")
else: 
   print ("user is no eligible for evening show")

is_member = False
is_weekend = False

discount = 0
if is_member and age >= 21:
   discont = 5
   print ("user qualifies for a memebership discount")
else:
   print ("user not eleigible for a discount")
   print ("Discount:", discount)

if is_weekend:
   extra_charges = 5
   print ("Extracharges will be applied")
else:
   print ("no extra_charges will be applied")
   print ("Extra charges:", extra_char

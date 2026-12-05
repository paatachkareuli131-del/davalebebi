#  1. კომენტარის სახით თქვენი სიტყვებით ახსენით როგორ მუშაობს and, or და not-ის ლოგიკა 

#  AND, OR და NOT არის ლოგიკური ოპერატორები, რომლებიც აერთიანებს ან ცვლის პირობებს და 
# გვაძლევს საბოლოო პასუხს — ჭეშმარიტია (True) თუ მცდარი (False). 

# 2." შექმენით ავტორიზაციის სისტემა: მომხამრებელს შემოაყვანინეთ username-ი და password-ი,
#   შეამოწმეთ თუ username-ი უდრის: "admin"-ს და პაროლი უდრის: "admin123", მაშინ დაუპრინტეთ: 
#   "Login successful!" სხვა შემთხვევაში: "Login failed!

# მომხმარებლისგან მონაცემების მიღება
username = input("შეიყვანეთ მომხმარებლის სახელი (username): ")
password = input("შეიყვანეთ პაროლი (password): ")

# ორივე პირობის ერთდროულად შემოწმება
if username == "admin" and password == "admin123":
    print("Login successful!")
else:
    print("Login failed!")



#  3. მომხმარებელს შემოაყვანინეთ ერთი კვირის დღე, თუ ეს დღე არის saturday ან sunday მაშინ
#   დაპრინტეთ: "It's the weekend!", სხვა შემთხვევაში: "It's a working day!"

# მომხმარებლისგან კვირის დღის მიღება
day = input("შეიყვანეთ კვირის დღე (ინგლისურად): ")

# ვამოწმებთ, არის თუ არა შეყვანილი დღე შაბათი ან კვირა
if day == "saturday" or day == "sunday":
    print("It's the weekend!")
else:
    print("It's a working day!")


#  4. მომხმარებელს შემოაყვანინეთ სრული გადასახადი, თუ ეს რიცხვი 100-ზე მეტია ან ტოლია 
#  და 500-ზე ნაკლებია დაუპრინტეთ: "You received a 10% discount!", სხვა შემთხვევაში: 
#  "No discount available!" 

# მომხმარებლისგან სრული გადასახადის მიღება და რიცხვად გარდაქმნა
total_bill = float(input("შეიყვანეთ სრული გადასახადი: "))

# ვამოწმებთ, არის თუ არა თანხა 100-ის ტოლი ან მეტი და 500-ზე ნაკლები
if total_bill >= 100 and total_bill < 500:
    print("You received a 10% discount!")
else:
    print("No discount available!")



# 5. მომხმარებელს შემოაყვანინეთ ტემპერატურა, თუ ეს რიცხვი ნაკლებია 0-ზე ან მეტია 35-ზე 
#  დაუპრინტეთ: "Extreme temperature!", სხვა შემთხვევაში: "Temperature is normal!"

# მომხმარებლისგან ტემპერატურის მიღება და რიცხვად გარდაქმნა
temperature = float(input("შეიყვანეთ ტემპერატურა: "))

# ვამოწმებთ, არის თუ არა ტემპერატურა 0-ზე ნაკლები ან 35-ზე მეტი
if temperature < 0 or temperature > 35:
    print("Extreme temperature!")
else:
    print("Temperature is normal!")



#  6. მომხმარებელს შემოაყვანინეთ რიცხვი, თუ ეს რიცხვი უნაშთოდ იყოფა 3-ზე ან 5-ზე 
#  დაპრინტეთ: "Special number!", სხვა შემთხვევაში: "Regular number!"

# მომხმარებლისგან მთელი რიცხვის მიღება
number = int(input("შეიყვანეთ რიცხვი: "))


if number % 3 == 0 or number % 5 == 0:
    print("Special number!")
else:
    print("Regular number!")



# 7. კომენტარის სახით მიუწერეთ თუ რა იქნება შედეგი(True/False):
#     A. not True or False and not True
#     B. True and not False or False
#     C. not (True or False) and True
#     D. False or True and not (False or False)
#     E. not True and (False or True) or False


# A. not True or False and not True
# ნაბიჯები: False or (False and False) -> False or False
# False

# B. True and not False or False
# ნაბიჯები: (True and True) or False -> True or False
# True

# C. not (True or False) and True
# ნაბიჯები: not True and True -> False and True
# False

# D. False or True and not (False or False)
# ნაბიჯები: False or (True and not False) -> False or (True and True) -> False or True
# True

# E. not True and (False or True) or False
# ნაბიჯები: (not True and True) or False -> (False and True) or False -> False or False
# False













    
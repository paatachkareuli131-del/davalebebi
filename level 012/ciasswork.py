
# 1. მომხმარებელს შემოაყვანინეთ ასაკი. თუ ასაკი 18-ზე ნაკლებია, დაუპრინტეთ
#  "You are a minor!", თუ ასაკი 18-დან 64-ის ჩათვლით არის, დაუპრინტეთ 
#  "You are an adult!", სხვა შემთხვევაში დაუპრინტეთ "You are a senior!"

# მომხმარებლისგან ასაკის შემოყვანა და მთელ რიცხვად (integer) გადაყვანა
age = int(input("გთხოვთ, შეიყვანოთ თქვენი ასაკი: "))

# პირობების შემოწმება
if age < 18:
    print("You are a minor!")
elif 18 <= age <= 64:
    print("You are an adult!")
else:
    print("You are a senior!")



# 2. მომხმარებელს შემოაყვანინეთ ორი რიცხვი. შეადარეთ ისინი და დაუპრინტეთ
#  რომელი რიცხვია უფრო დიდი. თუ რიცხვები ერთმანეთის ტოლია, დაუპრინტეთ 
#  "Numbers are equal!"


# მომხმარებლისგან ორი რიცხვის შემოყვანა (float იყენებს ათწილადებსაც)
num1 = float(input("შეიყვანეთ პირველი რიცხვი: "))
num2 = float(input("შეიყვანეთ მეორე რიცხვი: "))

# რიცხვების შედარება
if num1 > num2:
    print(f"უფრო დიდია: {num1}")
elif num2 > num1:
    print(f"უფრო დიდია: {num2}")
else:
    print("Numbers are equal!")


# 3. შექმენით მარტივი კალკულატორი. მომხმარებელს შემოაყვანინეთ ორი რიცხვი
#  და მათემატიკური ოპერაცია (+, -, *, /). if, elif და else-ის გამოყენებით 
#  შეასრულეთ შესაბამისი მოქმედება და დაუპრინტეთ შედეგი. გაითვალისწინეთ, 
#  რომ ნულზე გაყოფა არ შეიძლება

# მომხმარებლისგან ორი რიცხვისა და ოპერაციის შემოყვანა
num1 = float(input("შეიყვანეთ პირველი რიცხვი: "))
operation = input("აირჩიეთ მათემატიკური ოპერაცია (+, -, *, /): ")
num2 = float(input("შეიყვანეთ მეორე რიცხვი: "))

# ოპერაციის შემოწმება და შესაბამისი მოქმედება
if operation == "+":
    result = num1 + num2
    print(f"შედეგი: {result}")
elif operation == "-":
    result = num1 - num2
    print(f"შედეგი: {result}")
elif operation == "*":
    result = num1 * num2
    print(f"შედეგი: {result}")
elif operation == "/":
    # ნულზე გაყოფის შემოწმება
    if num2 == 0:
        print("შეცდომა: ნულზე გაყოფა არ შეიძლება!")
    else:
        result = num1 / num2
        print(f"შედეგი: {result}")
else:
    print("არასწორი ოპერაცია! გთხოვთ გამოიყენოთ +, -, * ან /")



# 4. მომხმარებელს შემოაყვანინეთ ტემპერატურა და ამინდის მდგომარეობა (sunny,
#  rainy, snowy). თუ ტემპერატურა 25-ზე მეტია და ამინდი მზიანია, დაუპრინტეთ 
#  "Perfect weather for a walk!", თუ ამინდი წვიმიანი ან თოვლიანია, დაუპრინტეთ
#   "Bad weather for a walk!", სხვა შემთხვევაში — "Normal weather!"

# მომხმარებლისგან ტემპერატურისა და ამინდის შემოყვანა
temperature = float(input("შეიყვანეთ ტემპერატურა: "))
weather = input("შეიყვანეთ ამინდის მდგომარეობა (sunny, rainy, snowy): ").strip().lower()

# პირობების შემოწმება
if temperature > 25 and weather == "sunny":
    print("Perfect weather for a walk!")
elif weather == "rainy" or weather == "snowy":
    print("Bad weather for a walk!")
else:
    print("Normal weather!")




# 5. მომხმარებელს შემოაყვანინეთ სამი ინფორმაცია: username, password და ასაკი.
#  თუ username არის "admin", password არის "Adm1n_123" და ასაკი 18 ან მეტია, 
#  დაუპრინტეთ "Full access granted!". თუ username და password სწორია, მაგრამ 
#  ასაკი 18-ზე ნაკლებია, დაუპრინტეთ "Limited access!". სხვა შემთხვევაში 
#  დაუპრინტეთ "Access denied!"

# მომხმარებლისგან მონაცემების შემოყვანა
username = input("შეიყვანეთ username: ")
password = input("შეიყვანეთ password: ")
age = int(input("შეიყვანეთ ასაკი: "))

# პირობების შემოწმება
if username == "admin" and password == "Adm1n_123":
    if age >= 18:
        print("Full access granted!")
    else:
        print("Limited access!")
else:
    print("Access denied!")


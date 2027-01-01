# 1. კომენტარის სახით, თქვენი სიტყვებით ახსენით როგორ მუშაობს if else-ი



# 2. მომხმარებელს შემოაყვანინეთ რიცხვი და შეამოწმეთ ეს რიცხვი ლუწია თუ კენტი, თუ ლუწია დაპრინტეთ: "Number is even" თუ არა: "Number is odd"

number = int(input("Enter a number: "))

if number % 2 == 0:
    print("Number is even")
else:
    print("Number is odd")


# 3. მომხმარებელს შემოაყვანინეთ სრული გადასახადი და თუ ეს რიცხვი 100-ზე მეტია მიეცით 10%-იანი ფასდაკლება თუ არა დაუპრინტეთ: "No discount!"

total = float(input("Enter total amount: "))

if total > 100:
    discounted_total = total * 0.9
    print(f"Discounted total: {discounted_total:.2f}")
else:
    print("No discount!")

# 4. მომხმარებელს შემოაყვანინეთ ტემპერატურა და შეამოწმეთ, თუ ტემპერატურა 25-ზე მეტია დაუპრინტეთ: "It's hot outside!" თუ არა: "It's not hot outside!"

temperature = float(input("Enter temperature: "))

if temperature > 25:
    print("It's hot outside!")
else:
    print("It's not hot outside!")

# 5. მომხმარებელს შემოაყვანინეთ ორი რიცხვი და შეადარეთ რომელი უფრო მეტია

first_num = float(input("Enter first number: "))
second_num = float(input("Enter second number: "))

if first_num > second_num:
    print(f"{first_num} is greater than {second_num}")
elif second_num > first_num:
    print(f"{second_num} is greater than {first_num}")
else:
    print("Both numbers are equal")

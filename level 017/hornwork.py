# 1. მომხმარებელს შემოაყვანინეთ რაიმე ტექსტი და იმედენჯერ დაპრინტეთ რამდენი character-იც არის სტრინგში

text = input("შეიყვანეთ ტექსტი: ")

for _ in range(len(text)):
    print(text)


#2. მომხმარებელს შემოაყვანინეთ ნებისმიერი რიცხვი, დადები ან უარყოფითი და შემოყვანილი რიცხვიდან დაითვალეთ/დაპრინტეთ ნულამდე

num = int(input("შეიყვანეთ ნებისმიერი მთელი რიცხვი: "))

if num > 0:
    for i in range(num, -1, -1):
        print(i)
elif num < 0:
    for i in range(num, 1, 1):
        print(i)
else:
    print(0)

#3. მომხმარებელს შემოაყვანინეთ რაიმე ტექსტი, while loop-სა და indexing-ის დამხმარებით დაპრინეტეთ თითოეული ასო

text = input("შეიყვანეთ ტექსტი: ")

i = 0
while i < len(text):
    print(text[i])
    i += 1

# 4. მომხმარებელს შემოაყვანინეთ 10 რიცხვი, შეამოწმეთ თითოეული რიცხვი თუ არის ლუწი/კენტი
#  დადებითი/უარყოფითი და დაპრინტეთ, ასევე გამოტანეთ ამ რიცხვების ჯამი მაგ: "this number: 5 is positive and even"

total_sum = 0

for i in range(10):
    num = int(input(f"შეიყვანეთ რიცხვი ({i + 1}/10): "))
    total_sum += num
    
    # ვამოწმებთ დადებითია, უარყოფითი თუ ნული
    if num > 0:
        sign = "positive"
    elif num < 0:
        sign = "negative"
    else:
        sign = "zero"
        
    # ვამოწმებთ ლუწია თუ კენტი
    if num % 2 == 0:
        parity = "even"
    else:
        parity = "odd"
        
    print(f"this number: {num} is {sign} and {parity}")

print(f"შემოყვანილი რიცხვების ჯამი: {total_sum}")


# 5. შექმენით ცვლადი და შეინახეთ ნებისმიერი რიცხვი, შემდეგ while loop-ის დახმარებით მომხმარებელს კითხეთ რომ გამოიცნოს ეს რიცხვი, ყოველ არასწორ პასუხზე დაუპრინტეთ მინიშნება: "Too high", "Too low"

# SUPER MEGA BOMBOCLAT BONUS TASK:
# შექმენით ბანკის სისტემა საწყისი თანხაა 1000₾ while loop-ის დახმარებით მომხმარებელს აარჩევინეთ ამ ოთხიდან ერთ-ერთი: 
# 1. check balance - ბალანსის შემოწმება
# 2. deposit - თანხის შეტანა
# 3. withdraw - თანხის გამოტანა
# 4. exit - სისტემიდან გამოსვლა
# შეამოწმეთ მომხმარებლის input-ები!

secret_number = 42
guess = None

while guess != secret_number:
    guess = int(input("გამოიცანით ჩაფიქრებული რიცხვი: "))
    
    if guess > secret_number:
        print("Too high")
    elif guess < secret_number:
        print("Too low")
    else:
        print("გილოცავთ, თქვენ გამოიცანით!")

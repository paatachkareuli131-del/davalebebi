# # 1. შექმენით ფუნქცია count_character(text, character="a") სადაც გადმოგეცემათ text-ი და character(default მნიშვნელობით "a") და უნდა დაითვალოთ თუ რამდენჯერ მეორდება ეს სიმბოლო, მაგ:
# #     text = "Hello World"
# #     character = "l"
# #     result --> 3

# def count_character(text, character="a"):
#     count = 0
#     for char in text:
#         if char == character:
#             count += 1
#     return count


# # 2. შექმენით ფუნქცია calculate_ticket(age, tickets=1) სადაც გადმოგეცემათ ასაკი და ბილეთების რაოდენობა(default მნიშვნელობით 1) და უნდა გაოთვალოთ საბოლოო ფასი:
# #     - თუ ასაკი 6-ზე ნაკლებია, ბილეთი უფასოა
# #     - თუ ასაკი 6-დან 17-მდეა, ბილეთი 10₾ ღირს
# #     - თუ ასაკი 18-დან 64-მდეა, ბილეთი 20₾ ღირს
# #     - თუ ასაკი 65-ზე მეტია, ბილეთი 12₾ ღირს
# #    მაგ:
# #     age = 15
# #     tickets = 3
# #     result --> 10 * 3 = 30₾
# #    შეამოწმეთ: 
# #     - თუ age-ი 0-ზე ნაკლებია ან 0-ის ტოლია დაუპრინტეთ: "Invalid age"
# #     - თუ tickets-ი 1-ზე ნაკლებია დაუპრინტეთ: "Invalid tickets"

# def calculate_ticket(age, tickets=1):
#     if age <= 0:
#         print("Invalid age")
#         return
#     if tickets < 1:
#         print("Invalid tickets")
#         return

#     if age < 6:
#         price = 0
#     elif age <= 17:
#         price = 10
#     elif age <= 64:
#         price = 20
#     else:
#         price = 12

#     total = price * tickets
#     print(f"{price} * {tickets} = {total}₾")

# # 3. შექმენით ფუნქცია calculate_average(start, end) რომელიც გამოითვლის საშვალო რიცხვს start-სა და end-ს შორის, მაგ:
# #     start = 1
# #     end = 5
# #     result --> (1 + 2 + 3 + 4 + 5) / 5 = 3

# def calculate_average(start, end):
#     if start > end:
#         print("Invalid range")
#         return

#     numbers = list(range(start, end + 1))
#     total = sum(numbers)
#     count = len(numbers)
#     average = total / count

#     if average.is_integer():
#         average = int(average)

#     expression = " + ".join(str(num) for num in numbers)
#     print(f"({expression}) / {count} = {average}")

# calculate_average(1, 5)  
# calculate_average(2, 5)  
# calculate_average(5, 1)  



# # 4. შექმენით ფუნქცია calculate_squares(n) რომელიც დაპრინტავს ყველა რიცხვს კვადრატში 1-დან n-ის ჩათვლის, მაგ:
# #     n = 5
# #     result --> 1, 4, 9, 16, 25
# #     #          1, 2, 3, 4,  5

# def calculate_squares(n):
#     if n < 1:
#         print("Invalid number")
#         return

#     squares = []
#     for i in range(1, n + 1):
#         squares.append(str(i ** 2))

#     print(", ".join(squares))


# # 5. შექმენით ფუნქცია calculate_distance(speed, time) რომელიც გამოითვლის მანძილს: მანძილი = სიჩქარე * დრო, მაგ:
# #     speed = 60კმ/სთ
# #     time = 2სთ
# #     result --> 60 * 2 = 120
# #    შეამოწმეთ:
# #     - თუ speed-ი 0-ზე ნაკლებია ან 0-ის ტოლია დაუპრინტეთ: "Invalid speed"
# #     - თუ time-ი 0-ზე ნაკლებია ან 0-ის ტოლია დაუპრინტეთ: "Invalid time"


# def calculate_distance(speed, time):
#     if speed <= 0:
#         print("Invalid speed")
#         return

#     if time <= 0:
#         print("Invalid time")
#         return

#     distance = speed * time
#     print(f"{speed} * {time} = {distance}")

def sum_numbers(n):
    if n < 0:
        print("Invalid number")
    else:
        i = 1
        total = 0
        parts = ""
        while i <= n:
            total += i
            if i == 1:
                parts = str(i)
            else:
                parts += f" + {i}"
            i += 1
        print(f"{parts} = {total}")


sum_numbers(5)
sum_numbers(3)
sum_numbers(1)
sum_numbers(0)
sum_numbers(-4)
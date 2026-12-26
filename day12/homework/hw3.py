user = "nika"
active = True

user == "nika" and active == True #True


plan = "free"
trial = False

plan == "pro" or trial == True #False


mode = "offline"
error = "none"
mode == "online" or error != "none" #False



val1 = 17
val2 = 3

val1 % 2 == 1 and val2 ** 2 == 9 #false


x =5
y = 12

not (x > 10) and y == 12 #True



a = 4
b = 8
c = 15

(a + b == 12 or c < 10) and b > a #True


temp = 22
humidity = 60

not (temp < 20 or humidity > 50) #False

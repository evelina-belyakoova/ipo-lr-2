n = int (input ("Введите количество школьников:"))
k =int (input("Введите количество яблок:"))
apples_students = k // n
remainder = k % n
print (f"Каждому школьнику достанется: = {apples_students}")
print(f"В корзине останется: = {remainder}")
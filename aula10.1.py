from datetime import date

data_atual = date.today()
data_atual_str = data_atual.strftime("%A %B/%Y")
print(type(data_atual))
print(data_atual_str)
print(type(data_atual_str))
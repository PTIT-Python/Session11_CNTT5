id_header = 'Mã SP'
name_header = 'Tên sản phẩm'
price_header = 'Giá bán'
quantity_header = 'Số lượng'

max_length_id = len(id_header)
max_length_name = len(name_header)
max_length_price = len(price_header)
max_length_quantity = len(quantity_header)

def format_table(id, name, price, quantity):
    price_format = f"{price:<{max_length_price}}" if isinstance(price, str) else f"{price:<{max_length_price},}"
    
    return f"{id:<{max_length_id}} | {name:<{max_length_name}} | {price_format} | {quantity:<{max_length_quantity}}"

inventory = [
    {"id": "P01", "name": "Laptop", "info": (15000000, 10)},
    {"id": "P02", "name": "Mouse", "info": (25000000, 50)},
    {"id": "P02", "name": "Chuột Iphone 15 Super ProMax", "info": (25000000, 50)}
]

print("--- Danh sách sản phẩm ---")

for item in inventory:
    if max_length_id < len(item["id"]):
        max_length_id = len(item["id"])

    if max_length_name < len(item["name"]):
        max_length_name = len(item["name"])
        
    if max_length_price < len(f"{item["info"][0]:,}"):
        max_length_price = len(f"{item["info"][0]:,}")

header = format_table(id_header, name_header, price_header, quantity_header)

print(header)
print("-" * len(header))

for item in inventory:  
    print(format_table(item['id'], item['name'], item['info'][0], item['info'][1]))

print("-" * len(header))

id_input = input("Nhập vào mã sản phẩm: ")
name_input = input("Nhập vào tên sản phẩm: ")
price_input = input("Nhập vào giá tiền sản phẩm: ")
quantity_input = input("Nhập vào số lượng sản phẩm: ")

inventory.append({
    "id": id_input,
    "name": name_input,
    "info": (int(price_input), int(quantity_input))
})

print("--- Danh sách sản phẩm ---")

for item in inventory:
    if max_length_id < len(item["id"]):
        max_length_id = len(item["id"])

    if max_length_name < len(item["name"]):
        max_length_name = len(item["name"])
        
    if max_length_price < len(f"{item["info"][0]:,}"):
        max_length_price = len(f"{item["info"][0]:,}")

header = format_table(id_header, name_header, price_header, quantity_header)

print(header)
print("-" * len(header))

for item in inventory:  
    print(format_table(item['id'], item['name'], item['info'][0], item['info'][1]))

print("-" * len(header))

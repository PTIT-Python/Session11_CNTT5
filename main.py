def demo():
    return 3, 5

def main():
    my_tuple = (1, 2, 3, 4)
    # my_tuple = tuple([1, 2, 3, 4])
    # my_tuple = 1, 2, 3, 4
    # my_tuple = (1)
    # my_tuple = 1
    
    # my_tuple[2] = 6
    
    # print(my_tuple)
    # print(type(my_tuple))
    
    # for index in range(len(my_tuple)):
    #     print(my_tuple[index])
    
    # for index, item in enumerate(my_tuple):
    #     print(f"{index} - {item}")
    
    # print(my_tuple.index(9))
    
    # Set
    my_list = [ 1, 2, 3, 4, 5, 1, 4 ]
    my_set = set(my_list)
    my_list = list(my_set)
    
    a, b = demo()
    
    print(a, b)
    
    # print(my_set)
    # print(my_list)
    # print(type(my_set))
    
    # my_set.add(5)
    # is_intersection = my_set.issubset([1, 2, 3, 4, 5, 6, 7, 8, 9])
    # new_set = my_set.symmetric_difference([2, 9, 10])
    
    # print(my_set)
    # print(new_set)
    
    # my_name = "a"
    # your_name = "b"
    
    # my_dict = {
    #     "my_name": "Nguyễn Văn A",
    #     "your_name": "Nguyễn Văn B",
    # }
    
    # my_dict["other_name"] = "Trần Văn T"
    
    # print(my_dict)
        
    # my_dict = dict([(1, "One"), (2, "Two"), (3, "Three")])
    
    # print(my_dict)
    
    # phones = ["Iphone 15 ProMax", "SamSung Galaxy", "Oppo AK", "Huawei 15", "Iphone 12", "Samsung S8 Pro"]

    # samsung_phone
    # samsung_phone = []
    # for phone in phones:
    #     if "samsung" in phone.lower():
    #         samsung_phone.append(phone)
    
    # lambda
    
    # samsung_phone = [phone for phone in phones if "samsung" in phone.lower()]
            
    # print(samsung_phone)
    
if __name__ == "__main__":
    main()

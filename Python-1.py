
Sum = [1,2,3, 4, 5, 6, 7, 8, 9];

def sum_finders(num_list):
  print(sum(num_list))

sum_finders(Sum)


number_list = [1, 2, 3, 4, 5 , 6, 7, 8, 9];

def even_numbers(even_list):
  even = []
  for n in even_list:
    if n % 2 == 0:
      even.append(n)
      print(even)

even_numbers(number_list)

Data = {
    "name": "John",
    "age": 30,
    "city": "New York",
}

for key, value in Data.items():
  print(key, ":", value);


numbers = [10, 25, 30];

max_number = (lambda lst: max(lst))(numbers)

print(max_number)
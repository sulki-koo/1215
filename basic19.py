def odd_even(num_list):
    odd = sum(num_list[::2])
    even = sum(num_list[1::2])
    return max(odd, even)

# print(odd_even([4, 2, 6, 1, 7, 6]))
# print(odd_even([-1, 2, 5, 6, 3]))

def five_people_each(names):
    return names[::5]

# print(five_people_each(["nami", "ahri", "jayce", "garen", "ivern", "vex", "jinx"]))

def to_do_list(todo_list, finished):
    return [todo for todo, done in zip(todo_list, finished) if not done]

# print(to_do_list(["problemsolving", "practiceguitar", "swim", "studygraph"], [True, False, True, False]))

def add_until_bigger_than_n(numbers, n):
    result = 0
    for num in numbers:
        result += num
        if result > n:
            return result

# print(add_until_bigger_than_n([34, 5, 71, 29, 100, 34], 123))
# print(add_until_bigger_than_n([58, 44, 27, 10, 100], 139))

def seq_and_interval_query1(arr, queries):
    '''
    queries = [s, e]
    s <= i <= e 인 경우 arr[i] + 1
    '''
    result = arr
    
    for s, e in queries:
        for i in range(len(arr)):
            if s <= i <= e:
                result[i] += 1
    
    return result

print(seq_and_interval_query1([0, 1, 2, 3, 4], [[0, 1],[1, 2],[2, 3]]))
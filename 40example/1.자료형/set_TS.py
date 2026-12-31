#set() 자료형은 중복이 없는 자료형
#set() 안에 [] 리스트의 형태로 데이터를 넣어줌
a_set = set([1,2,3,4,5])

b_set = set([1,1,2,2,3,3,4,5,6])
print(b_set)
# set형은 중복제거하고 순서도 없다.
c_set = set("python40example")
print(c_set)
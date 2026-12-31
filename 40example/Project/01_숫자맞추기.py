# 1부터 100까지의 임의의 수를 생성하고 생성된 임의의 수를 맞추는 프로그램
import random   
random_number = random.randint(1,100)
#print(random_number)
game_count=1
while True:
    my_number = int(input("1부터 100까지의 임의의 수를 입력하세요: "))
    if my_number > random_number:
        print("입력한 수가 더 큽니다.")
        game_count += 1
    elif my_number < random_number:
        print("입력한 수가 더 작습니다.")
        game_count += 1
    else:
        print("맞췄습니다!")
        print("시도 횟수:", game_count)
        break   
    game_count += 1
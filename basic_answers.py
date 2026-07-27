"""basic_questions.py 정답 예시"""


print("\n[문제 1]")
print("파이썬 시작!")


print("\n[문제 2]")
name = "철수"
print(f"제 이름은 {name}입니다.")


print("\n[문제 3]")
age = input("나이를 입력하세요: ")
print(f"입력한 나이는 {age}살입니다.")


print("\n[문제 4]")
num1 = int(input("첫 번째 숫자: "))
num2 = int(input("두 번째 숫자: "))
print(f"두 숫자의 합계는 {num1 + num2}입니다.")


print("\n[문제 5]")
score = 75
if score >= 60:
    print("합격")
else:
    print("불합격")


print("\n[문제 6]")
for n in range(5):
    print("안녕하세요")


print("\n[문제 7]")
for n in range(1, 6):
    print(n)


print("\n[문제 8]")
fruits = ["사과", "바나나", "딸기"]
for fruit in fruits:
    print(fruit)


print("\n[문제 9]")
numbers = [10, 30, 20, 50, 40]
print(f"합계: {sum(numbers)}")
print(f"최댓값: {max(numbers)}")
print(f"최솟값: {min(numbers)}")


print("\n[문제 10]")
while True:
    password = input("비밀번호를 입력하세요: ")

    if password == "python":
        print("로그인 성공!")
        break

    print("비밀번호가 틀렸습니다.")

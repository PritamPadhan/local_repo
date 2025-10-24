# write a function a detect a number is prime or not
n = 29
m = 40
def is_prime(n):
    if n <= 1:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True
print(f"{n} is prime: {is_prime(n)}")
print(f"{m} is prime: {is_prime(m)}")
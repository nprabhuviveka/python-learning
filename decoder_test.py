""" def kaaval(seyal):
    def suththi():
        print("Starting the function")
        seyal()
        print("Ending the function")
    return suththi

@kaaval
def vanakkam():
    print("Vanakkam")

vanakkam()


import asyncio

async def make_tea(name):
    print(name, "milk is on the stove")
    await asyncio.sleep(2)
    print(name, "tea is ready")

async def shop():
    await asyncio.gather(
        make_tea("Ramu"),
        make_tea("Somu"),
        make_tea("Babu"),
    )

asyncio.run(shop()) 


def count_up(limit):
    n = 1
    while n <= limit:
        yield n
        n = n + 1

for number in count_up(3):
    print(number)"""

def add(a: int, b: int) -> int:
    return a + b

print(add("c", "d"))
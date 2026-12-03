counter = 0
def badFib(n):
    global counter
    counter += 1
    if n <= 1:
        return n
    return badFib(n-1) + badFib(n-2)

def fib(n):
    global counter
    memory = [0,1]
    for i in range(2,n+1):
        counter +=1
        memory.append(memory[i-1] + memory[i-2])
    return memory[n]

memory = {}
def memFib(n):
    global memory
    global counter
    counter += 1
    if n <= 1:
        return n
    # Check if solved the sub problem
    if n in memory:
        return memory[n]

    # recursive
    memory[n] = memFib(n-1) + memFib(n-2)
    return memory[n]

def coinProb(coinList, target):
    memory = [0] # starting memory, takes 0 coins to reach 0
    parent = [-1]
    for i in range(1, target+1):
        smallestCoinAmt = target+1
        coinUsed = -1
        for coin in coinList:
            if coin <= i and smallestCoinAmt > memory[i - coin]:
                smallestCoinAmt = memory[i - coin]
                coinUsed = coin # which coin did we use for this 
                                # smallest coin amt?
        memory.append(smallestCoinAmt + 1)
        parent.append(coinUsed) # append that coin used

    print(memory)
    print(parent)
    return memory[target]


print(memFib(100))
print(f"Counter: {counter}")
print(coinProb([1,3,4], 7))
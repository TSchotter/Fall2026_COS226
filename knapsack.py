def knap(items, capacity):
    # construct no-items row
    dp = [[0] * (capacity+1)]
    parent = [[0] * (capacity+1)]

    for i in range(1, len(items)+1):
        currentRow = [0]
        currentParent = [0]
        currentItem = items[i-1]
        itemCost = currentItem[0]
        itemValue = currentItem[1]
        for j in range(1, capacity+1):
            # j = capacity that we're solving for
            # i = row of the table that we're solving
            valueAbove = dp[i-1][j]
            if (itemCost <= j and (valueAbove < dp[i-1][j-itemCost]+itemValue)): 
                # if itemCost is small enough and it's better
                # than the value in the row above
                currentRow.append(dp[i-1][j-itemCost] + itemValue)
                currentParent.append(itemCost)
            else: # otherwise, copy the value above us
                currentRow.append(valueAbove)
                #above row parent value
                currentParent.append(parent[i-1][j])

        dp.append(currentRow)
        parent.append(currentParent)

    c = capacity
    r = len(items)
    while (c > 0):
        print("Items: ", parent[r][c])
        c -= parent[r][c]
        r -= 1
    return dp[len(items)][capacity]

def main():
    items = [(1,15),(3,50),(4,60)]
    print(knap(items, 5))

main()
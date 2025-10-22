#Exercise 7
#Using the range(Start, Stop, Step) function it can generate a sequence

print('Loop 1: Counting up from 0 to 50 by 1') #This will count up from 0 to 50, it will start at 0 then to 50 and it will not count 51, the 1 indicates the number of addition.
for i in range(0, 51, 1):
    print(i)
    
print('Loop 2: Counting down from 50 to 0 by 1') #This will count down from 50 to 0, it will not count -1 because it stops before it. -1 is for the amount of subtraction.
for i in range(50, -1, -1):
    print(i)
    
print('Loop 3: Counting up from 30 to 50 by 1') #This will count up from 30 to 50, doesn't go up to 51 because it stops before it. 1 is for the amount to be added.
for i in range(30, 51, 1):
    print(i)
    
print('Loop 4: Counting down from 50 to 10 by 2') #This will count down from 50 to 10, will stop at 10 as it doesn't go past that. decreases by 2 because of step: -2
for i in range(50, 9, -2):
    print(i)
    
print('Loop 5: Counting up from 100 to 200 by 5') #This will count from 100 to 200 by 5s because of the step:5 and will stop at 200 because it will stop exactly before the amount put in the stop bar.
for i in range(100, 205, 5):
    print(i)
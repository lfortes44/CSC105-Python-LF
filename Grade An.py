#Leaf
#Grade Analyzer
#I enjoyed putting what we've learned so far into use.
#I struggled with the else. I don't know why but I can't get it right.
#I learned:
#1 to focus on each line of code because when you jump around it's harder to find your mistakes.
#2 I need to work on shortcuts
#3 Indentations can mess up your entire code if not correct. 


input ('What is your name?: ')

grade1 = int( input ('Input your highest test score: ') )
grade2 = int( input ('Input second highest test score: ') )
grade3 = int( input ('Input third highest test score: ') )
grade4 = int( input ('Input fourth highest test score: ') )

A_Grade = 90
B_Grade = 80
C_Grade = 70
D_Grade = 60

iAverage1 = (grade1 + grade2 + grade3) / 3

iAverage2 = (grade1 + grade2 + grade3 + grade4) / 4


input (' Do you wish to drop the lowest grade Y or N?: ')
if ('Y'):
    print ('your average score is' , format(int (iAverage1)))

elif ('N'):
    print ('your average score is' , format(int (iAverage2)))
    

if iAverage1 >= A_Grade:
    print ('This is an A.')
else:
    if iAverage1 >= B_Grade:
        print ('This is a B.')
    else:
        if iAverage1 >= C_Grade:
            print ('This is a C.')
        else:
            if iAverage1 >= D_Grade:
                print ('This is a D.')
            else:
                print(' This is an F.')
if iAverage2 >= A_Grade:
    print ('This is an A.')
else:
    if iAverage2 >= B_Grade:
        print ('This is a B.')
    else:
        if iAverage2 >= C_Grade:
            print ('This is a C.')
        else:
            if iAverage2 >= D_Grade:
                print ('This is a D.')
            else:
                print(' This is an F.')



#print('I dont understand how to get else to work')
#raise SystemExit
    

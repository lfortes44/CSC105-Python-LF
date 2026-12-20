

sNameLF = input ('What is your name?: ')

iGrade1LF = int( input ('Input your highest test score: ') )
iGrade2LF = int( input ('Input second highest test score: ') )
iGrade3LF = int( input ('Input third highest test score: ') )
iGrade4LF = int( input ('Input fourth highest test score: ') )


sDropLowest = input ('Do you want to drop the lowest score Y or N: ')


if iGrade1LF < 0 or iGrade2LF < 0 or iGrade3LF < 0 and iGrade4LF < 0:
    print("All test scores must be >= 0")
    exit(1)


if sDropLowest != 'Y' and sDropLowest != 'y' and sDropLowest != 'N' and sDropLowest != 'n':
    print("Enter a Y or N.")
    exit(1)

iLowest = 0
iNbOfTests =0
if (sDropLowest == 'N' or sDropLowest == 'n'):
   #fAvg = (iGrade1LF + iGrade2LF + iGrade3LF + iGrade4LF) / 4
    iNbOfTests = 4

else:
    iNbOfTests =3
    if iGrade1LF < iGrade2LF and iGrade1LF < iGrade3LF and iGrade1LF < iGrade4LF:
        iLowest = iGrade1LF
    elif iGrade2LF < iGrade3LF and iGrade2LF < iGrade4LF:
        iLowest = iGrade2LF
    elif iGrade3LF < iGrade4LF:
        iLowest = iGrade3LF
    else:
        iLowest = iGrade4LF

   # fAvg = (iGrade1LF + iGrade2LF + iGrade3LF + iGrade4LF - iLowest) / 3

fAvg = (iGrade1LF + iGrade2LF + iGrade3LF + iGrade4LF - iLowest) / iNbOfTests
print (f'{sNameLF} your average score is: {fAvg:.1f}')



if fAvg >= 97.0:
    sLetterGrade = 'A+'
elif fAvg >= 94:
     sLetterGrade = 'A'
elif fAvg >= 90:
    sLetterGrade = 'A-'
elif fAvg >= 87:
    sLetterGrade = 'B+'
elif fAvg >= 84:
    sLetterGrade = 'B'
elif fAvg >= 80:
    sLetterGrade = 'B-'
elif fAvg >= 77:
    sLetterGrade = 'C+'
elif fAvg >= 74:
    sLetterGrade = 'C'
elif fAvg >= 70:
    sLetterGrade = 'C-'
elif fAvg >= 67:
    sLetterGrade = 'D+'
elif fAvg >= 64:
    sLetterGrade = 'D'
elif fAvg >= 60:
    sLetterGrade = 'D-'
else:
    sLetterGrade = 'F'

print (f'Letter grade is {sLetterGrade}')


english_test_score={

"Desire":98,
"Eric":80,
"Paul":65,
"John":34,
"Mark":75,
"Simon":77,
"Andrew":90,
"Mary":83,
"Patricia":81,
"chimwemwe":78,
"Grace":56,
"Frank":90,
"kilm":23,
"Jenifa":78,
"Angel":45,

}

average=sum(english_test_score.values())/len(english_test_score)
print(f'The average: {average}')

highest_score=max(english_test_score.values())

for student, score in english_test_score.items():
    if score == highest_score:
        print(f'The highest score: {student} with {score}')

english_test_score["kilm"]=72

for student, score in english_test_score.items():
    if score > 80:

        print(f'{student}: {score}')
       


























# 1. Testing comparison & Boolean logic
x = 15
y = 20

print('x == y:', x == y)
print('x != y:', x != y)
print('x < y and y >= 20:', x < y and y >= 20)
print('x > 50 or y == 20:', x > 50 or y == 20)
print('not (x == y):', not (x == y))

# 2. Testing if / elif / else branches
print('\n--- Qualifier Eligibility Checker ---')
score = int(input('Enter your practice test score (0-100): '))
assignment_avg = int(input('Enter your assignment average (0-100): '))

if score >= 85 and assignment_avg >= 40:
    print('Distinction! Ready for top-tier performance.')
elif score >= 40 and assignment_avg >= 40:
    print('Qualified! You cleared the cutoff.')
elif assignment_avg < 40:
    print('Not eligible: Assignment average must be at least 40.')
else:
    print('Did not clear the exam cutoff. Keep practicing!')
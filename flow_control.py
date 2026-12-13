# ==========================================
# CHAPTER 2: IF-ELSE AND FLOW CONTROL NOTES
# ==========================================

# --- 1. BOOLEAN VALUES ---
True                # Boolean value representing truth (must start with capital T).
False               # Boolean value representing falsehood (must start with capital F).
# Note: Putting quotes around them ('True') makes them strings, not Booleans.


# --- 2. COMPARISON OPERATORS (Evaluate to True or False) ---
42 == 42            # Equal to ---> True
42 != 99            # Not equal to ---> True
10 < 20             # Less than ---> True
20 > 10             # Greater than ---> True
10 <= 10            # Less than or equal to ---> True
15 >= 20            # Greater than or equal to ---> False
42 == '42'          # Always False (an integer is never equal to a string).
# Note: '=' assigns a value to a variable (x = 5), while '==' compares two values (x == 5).


# --- 3. BOOLEAN OPERATORS (and, or, not) ---
True and True       # 'and' evaluates to True ONLY if BOTH sides are True ---> True
True and False      # ---> False

True or False       # 'or' evaluates to True if AT LEAST ONE side is True ---> True
False or False      # ---> False

not True            # 'not' flips the Boolean value to its opposite ---> False
not False           # ---> True

# Order of evaluation (Precedence):
# 1. Comparison operators (==, !=, <, >, <=, >=)
# 2. not
# 3. and
# 4. or


# --- 4. BLOCKS OF CODE & INDENTATION RULES ---
# - A block starts after a colon (:) when indentation increases (standard: 4 spaces).
# - Blocks can contain nested blocks inside them.
# - A block ends when indentation returns to the previous level.





# --- 5. RUNNABLE EXAMPLE: IF, ELIF, AND ELSE ---
print('--- Qualifier Eligibility Checker ---')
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
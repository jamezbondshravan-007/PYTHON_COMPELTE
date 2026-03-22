"""
Write a program to check whether a number is positive, negative, or zero.
"""
"""
num = float(input())

if num > 0:
    print("positive")
elif num < 0:
   print(negative)
else:
    print(zero)
  """



"""
Accept a student’s marks and print the grade using:
≥ 90: A
80–89: B
70–79: C
60–69: D
< 60: Fail
"""


"""
marks = float(input("Enter marks: "))

if marks >= 90:
    print("Grade: A")
elif marks >= 80:
    print("Grade: B")
elif marks >= 70:
    print("Grade: C")
elif marks >= 60:
    print("Grade: D")
else:
    print("Grade: Fail")
    """
    
    
    
"""
Write a program to determine the largest of three numbers without using built-in functions
"""
"""
a = float(input("Enter first number: "))
b = float(input("Enter second number: "))
c = float(input("Enter third number: "))

if a >= b and a >= c:
    print("Largest number is:", a)
elif b >= a and b >= c:
    print("Largest number is:", b)
else:
    print("Largest number is:", c)
  """




"""
Input a year and check whether it is a leap year.  
  """



"""
year = int(input("Enter year: "))

if year % 400 == 0:
    print("Leap Year")
elif year % 100 == 0:
    print("Not a Leap Year")
elif year % 4 == 0:
    print("Leap Year")
else:
    print("Not a Leap Year")  
    """
    
    


"""
Accept a character and check if it is a vowel or consonant.
"""

"""
ch = input("Enter the value: ")

if ch in("a","e","i","o","u","A","E","I","O","U"):
    print("vowel")
else:
    print("constant")
"""



"""
Print the multiplication table of a number entered by the user.
"""


"""
num = int(input("Enter a number: "))

for i in range(1, 11):
    print(num, "x", i, "=", num * i)
"""


"""
Print all even numbers from 1 to 100 using a for loop.
"""
"""
for i in range(2, 101, 2):
    print(i)
"""



"""
Print the sum of all digits in a number.
"""

""""
num = int(input("Enter a number: "))
sum = 0

while num > 0:
    digit = num % 10
    sum += digit
    num = num // 10

print("Sum of digits:", sum)
"""


"""
Count the number of uppercase letters in a given string.
"""

"""
text = input("Enter a string: ")
count = 0

for ch in text:
    if ch.isupper():
        count += 1

print("Number of uppercase letters:", count)
"""


"""
. Print a pattern:
*
**
***
****
"""

"""
for i in range(1, 5):
  print("*" * i)
"""    



"""
Write a program to print numbers from 1 to n using a while loop.
"""

"""
n = int(input("Enter a number: "))

i = 1
while i <= n:
    print(i)
    i += 1
"""



"""
Reverse a given number using a while loop.
"""

"""
num = int(input("Enter a number: "))
reverse = 0

while num > 0:
    digit = num % 10
    reverse = reverse * 10 + digit
    num = num // 10

print("Reversed number:", reverse)
"""



"""
Keep asking the user for input until they enter ‘stop’.
"""
"""
while True:
    user_input = input("Enter something (type 'stop' to end): ")
    
    if user_input == "stop":
        break
    
    print("You entered:", user_input)
"""


"""
. Generate the Fibonacci series up to n terms using a while loop.
"""

"""
n = int(input("Enter number of terms: "))

a = 0
b = 1
count = 0

while count < n:
    print(a, end=" ")
    next_num = a + b
    a = b
    b = next_num
    count += 1
"""


"""
Sum all positive numbers until the user enters a negative number
"""

"""
total = 0

while True:
    num = float(input("Enter a number: "))
    
    if num < 0:
        break
    
    total += num

print("Sum of positive numbers:", total)

"""



"""
Use break to stop a loop when the number 13 is reached (1–50).
"""

"""
for i in range(1, 51):
    if i == 13:
        break
    print(i)
"""


"""
Use continue to skip printing numbers divisible by 5 (1–50).
"""

"""
for i in range(1, 51):
    if i % 5 == 0:
        continue
    print(i)
"""


"""
Demonstrate pass inside a loop where nothing happens for odd numbers.
"""

"""
for i in range(1, 11):
    if i % 2 != 0:
        pass
    else:
        print(i)
"""






"""
Use a loop with else to check if a number is prime:
Loop ends normally → prime
If divisible → break
"""

"""
num = int(input("Enter a number: "))

for i in range(2, num):
    if num % i == 0:
        print("Not Prime")
        break
else:
    print("Prime")
"""





"""
Find the first number divisible by both 4 and 6 in the range 1–100 using break.
"""


"""
for i in range(1, 101):
    if i % 4 == 0 and i % 6 == 0:
        print("First number:", i)
        break
"""




"""
Nested loop: Print a square pattern of size n.
"""

"""
n = int(input())

for i in range(n):
    print("*" * n)
    
    """


"""
Print numbers 1–50 but print “FizzBuzz” if divisible by both 3 and 5.
"""

"""
for i in range(1, 51):
    if i % 3 == 0 and i % 5 == 0:
        print("FizzBuzz")
    else:
        print(i)
"""


"""
Using nested if-else inside a loop, classify numbers from 1–20 as:
Even
Odd
Prime
"""

"""
for num in range(1, 21):
    print("Number:", num)

    # Even or Odd
    if num % 2 == 0:
        print("Even")
    else:
        print("Odd")

    # Prime check
    if num < 2:
        print("Not Prime")
    else:
        for i in range(2, num):
            if num % i == 0:
                print("Not Prime")
                break
        else:
            print("Prime")

    print()  # blank line for clarity
"""





""""cia-2"""









""""Import the necessary Python libraries (pandas, numpy, matplotlib, seaborn, scipy.stats) and read the wine dataset from a CSV file into a DataFrame. Display the first five rows."""
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from scipy import stats
from scipy.stats import levene
df = pd.read_csv(r"C:\Users\Asus\Desktop\winequality.csv")

"""Identify the types of data (Nominal, Ordinal, Scale, Ratio) present in the dataset. Compute the mean, median, and mode for the alcohol column."""

"""
mean_val = df["alcohol"].mean()
median_val = df["alcohol"].median()
mode_val = df["alcohol"].mode()[0]

print("Mean:", mean_val)
print("Median:", median_val)
print("Mode:", mode_val)
"""
















"""Create a Histogram (20 bins) to visualize the distribution of alcohol content with appropriate title, axis labels, and grid."""

"""
plt.hist(df["alcohol"], bins=20,color="red")
plt.title("Distribution of Alcohol Content")
plt.xlabel("Alcohol")
plt.ylabel("Frequency")
plt.grid(True)

plt.show()
"""


"""Create a Bar Plot showing the average alcohol content for each wine quality category with proper formatting"""

"""
avg_alcohol = df.groupby("quality")["alcohol"].mean()
avg_alcohol.plot(kind="bar")
plt.title("Average Alcohol Content by Wine Quality")
plt.xlabel("Wine Quality")
plt.ylabel("Average Alcohol")
plt.grid(True)

plt.show()
"""

""""Compute the following measures of variability for the alcohol column: Range, Inter Quartile Range (IQR), Standard Deviation, Variance"""

"""
# Range
range_val = df["alcohol"].max() - df["alcohol"].min()

# Quartiles
Q1 = df["alcohol"].quantile(0.25)
Q3 = df["alcohol"].quantile(0.75)

# IQR
iqr = Q3 - Q1

# Standard Deviation
std_dev = df["alcohol"].std()

# Variance
variance = df["alcohol"].var()

print("Range:", range_val)
print("IQR:", iqr)
print("Standard Deviation:", std_dev)
print("Variance:", variance)
"""


"""Create a Boxplot to compare the distribution of volatile acidity across different wine quality levels"""

"""
avg_alcohol = df.groupby("quality")["alcohol"].mean()
avg_alcohol.plot(kind="box",color="green")

plt.title("Average Alcohol Content by Wine Quality")
plt.xlabel("Wine Quality")
plt.ylabel("Average Alcohol")
plt.grid(True)

plt.show()
"""

"""Create a Scatter Plot to analyze the relationship between alcohol and wine quality with proper chart formatting"""
"""
plt.scatter(df["alcohol"], df["quality"], color='green')

plt.title("Alcohol vs Wine Quality")
plt.xlabel("Alcohol")
plt.ylabel("Wine Quality")
plt.grid(True)

plt.show()
"""


"""Create a Line Plot showing the average sulphates for each wine quality level"""

"""
avg_sulphates = df.groupby("quality")["sulphates"].mean()

avg_sulphates.plot(kind="line")

plt.title("Average Sulphates by Wine Quality")
plt.xlabel("Wine Quality")
plt.ylabel("Average Sulphates")
plt.grid(True)

plt.show()
"""

""" •	Perform a One-Sample t-test to check whether the mean alcohol content is significantly different from 10% at the 5% significance level and interpret the result."""

"""

from scipy import stats

t_stat, p_value = stats.ttest_1samp(df["alcohol"], 10)

print("t-stat:", t_stat)
print("p-value:", p_value)
"""

""""Perform an Independent Samples t-test to compare the mean alcohol content of wines with quality ≥ 6 and wines with quality < 6, including Levene’s test, and interpret the result."""

"""
# Create groups
lev_stat, lev_p = levene(high_quality, low_quality)
high_quality = df[df["quality"] >= 6]["alcohol"]
low_quality = df[df["quality"] < 6]["alcohol"]

# Levene’s Test
lev_stat,ArithmeticErrorlev_p = levene(high_quality, low_quality)
print("Levene p-value:", lev_p)

# Independent Samples t-test
t_stat, p_value = stats.ttest_ind(high_quality, low_quality,equal_var=(lev_p > 0.05))

print("t-statistic:", t_stat)
print("p-value:", p_value)
"""


"""Create a new column alcohol_increased by increasing alcohol content by 10% and perform a Paired Sample t-test between alcohol and alcohol_increased"""


"""
df["alcohol_increased"] = df["alcohol"] * 1.10

# Paired t-test
t_stat, p_value = stats.ttest_rel(df["alcohol"], df["alcohol_increased"])

print("t-statistic:", t_stat)
print("p-value:", p_value)
"""

""" Perform a One-Way ANOVA to test whether the mean alcohol content differs across different wine quality levels and interpret the result."""

"""
# Create groups based on quality
groups = [df[df["quality"] == q]["alcohol"] for q in df["quality"].unique()]

# ANOVA test
f_stat, p_value = stats.f_oneway(*groups)

print("F-statistic:", f_stat)
print("p-value:", p_value)
"""



"""
from scipy.stats import chi2_contingency
# Create alcohol_level categories
df["alcohol_level"] = pd.cut(
    df["alcohol"],
    bins=[0, 10, 12, df["alcohol"].max()],
    labels=["Low", "Medium", "High"]
)

# Create contingency table
table = pd.crosstab(df["alcohol_level"], df["quality"])

print(table)

# Chi-Square Test
chi2, p, dof, expected = chi2_contingency(table)

print("Chi-square:", chi2)
print("p-value:", p)
"""






"""

TWO MARKS

Unit I – Data Types and Operators 
1.	What are arithmetic operators in Python? Give two examples.
2.	What is a string in Python?
3.	What are integer data types in Python? Give an example.
4.	What are comparison (relational) operators? Give two examples.
5.	What is the purpose of logical operators in Python?
6.	What are assignment operators in Python?
7.	What is the difference between identity operators and membership operators?
8.	What is a Boolean data type?
9.	What is a Python expression?
10.	What are list operations?
11.	What is list slicing? Give an example.
12.	Differentiate between a list and a tuple.
13.	What is a tuple in Python?
14.	What is a set in Python?
15.	What is a dictionary in Python?
16.	What are bitwise operators?
17.	How do membership operators work in Python?
18.	What are the common methods used with lists?
19.	What is the difference between mutable and immutable data types in Python?
20.	How are elements accessed in a dictionary?



Unit II – Conditional Statements, Looping and Functions 
1.	Write the syntax of the if statement in Python.
2.	What is the purpose of the else block in conditional statements?
3.	What is an elif statement used for?
4.	Differentiate between for loop and while loop.
5.	What is a loop in Python?
6.	Name the looping statements used in Python.
7.	What is the use of the break statement?
8.	What does the continue statement do in a loop?
9.	What is the purpose of the pass statement?
10.	What is the use of else with loops?
11.	What is meant by loop control statements?
12.	What is a function in Python?
13.	Write the syntax for defining a function in Python.
14.	What is meant by calling a function?
15.	What is the difference between global and local variables?
16.	What is the scope of a local variable?
17.	What is PIP in Python?
18.	Why is PIP used in Python programming?
19.	How are packages installed using PIP?
20.	What are the advantages of using functions in Python


Unit III – NumPy, Pandas and Matplotlib 
1.	What is NumPy and why is it used in Python?
2.	Mention any two features of NumPy.
3.	What is an array in NumPy?
4.	What is Pandas used for in data analysis?
5.	Define a DataFrame in Pandas.
6.	What is the purpose of the describe() function in Pandas?
7.	What is the difference between loc and iloc in Pandas?
8.	What is the use of iloc in Pandas?
9.	What is the purpose of Matplotlib?
10.	What is the purpose of plt.show() in Matplotlib?
11.	Write the syntax to create a line plot using Matplotlib.
12.	Write the syntax to create a scatter plot using Matplotlib.
13.	When is a bar plot used?
14.	What is a boxplot used for in data visualization?
15.	What information does a histogram display?
16.	What is a scatter plot used for?
17.	What is a line plot commonly used to represent?
18.	What is meant by formatting charts in Matplotlib?
19.	What types of plots can be created using Matplotlib? Name any two.
20.	How does Pandas help in handling structured datasets?


Unit IV – Descriptive Statistics 
1.	What are the different types of data in statistics?
2.	What is nominal data?
3.	What is ordinal data?
4.	What is the difference between ratio scale and interval scale?
5.	Define mean in statistics.
6.	What is median?
7.	What is mode?
8.	Define mean, median, and mode collectively.
9.	What is the purpose of a bar chart?
10.	When is a pie chart used?
11.	What is a box plot used to represent?
12.	What is range in statistics?
13.	What is interquartile range (IQR)?
14.	What is standard deviation?
15.	What is skewness?
16.	What is kurtosis?
17.	What does a histogram represent?
18.	What is meant by measures of variability?
19.	Why are measures of central tendency important?
20.	What does skewness indicate about a dataset?


Unit V – Statistical Inference and Hypothesis Testing 
1.	What is a population in statistics?
2.	What is a sample in statistics?
3.	Differentiate between population and sample.
4.	What is hypothesis testing?
5.	What is a null hypothesis (H₀)?
6.	What is an alternative hypothesis (H₁)?
7.	What is the level of significance in hypothesis testing?
8.	What is a Type I error?
9.	What is a Type II error?
10.	What decision is made if p-value < level of significance?
11.	What decision is made if p-value > level of significance?
12.	What is a one-sample t-test used for?
13.	When is a paired sample t-test used?
14.	What is an independent samples t-test?
15.	What is the purpose of one-way ANOVA?
16.	What is the Chi-Square test used for?
17.	What is a p-value in hypothesis testing?
18.	What is statistical inference?
19.	What is the importance of sampling in statistics?
20.	Why are hypothesis tests used in data analysis?


"""




# python strings

s="machine learning"

#1.string indexing
print(s[0])
print(s[-1])

#2. string length
print(len(s))

#3 string slicing
print(s[0:7])
print(s[::-1])

# 4. Uppercase and lowercase
print(s.upper())
print(s.lower())
print(s.title())
print(s.capitalize())

# 5. Remove extra spaces
text="    Hello Python   "
print(text.strip())
print(text.lstrip())
print(text.rstrip())

#6 Replace
print(s.replace("machine","Deep"))

#7.split
print(s.split())

#8 join
words=["Hello","python"]
print(" ".join(words))

#9 find and count

print(s.find("Learning"))
print(s.count("a"))


#10 startswith and endswith

print(s.startswith("machine"))
print(s.endswith("learning"))

# 11. String checking

print("python".isalpha())
print('123'.isdigit())
print("python123".isalnum())
print("hello".islower())
print("Hello".isupper())

# 12. String concatenation
a = "Hello"
b = "World"
print(a + " " + b)

# 13. String repetition

print("Python " * 3)

# 14. String formatting
name="umesh"
print(f"my name is {name}")
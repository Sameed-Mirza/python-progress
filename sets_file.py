a = {1,2,3,4}
b = {3,4,5,6}
# 1. Union - Combines all elements from both sets, no duplicates.
print(a.union(b)) 

# 2. Intersection - Shows the common elements in both the sets
print(a.intersection(b))

#3. Difference - Removes the common elements in set a that are also in set b, 
# prints the remaining elements in set a  
print(a.difference(b))

#4. Symmetric difference - Removes the common items in both sets,
#prints the remaining unique elements.
print(a.symmetric_difference(b))

#5. You're given a list with repeated words. Write a program that builds a set without using set() directly.
words = ["python", "java", "python", "c++", "java", "go"]

unique_words = set() #Start wirh an empty set

for word in words: # Goes through each word iin the list 
    if word not in unique_words: #if the word hasent been added yet 
        unique_words.add(word) # Add it to the set

print("Unique words:", unique_words)
print("Count:", len(unique_words))
          




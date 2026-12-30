# Day 17: Working with Lists (.append, .remove, and Indexing)

# 1. Start with a list of five study topics
topics = ["Variables", "Strings", "Conditionals", "Loops", "Lists"]
print("Starting topics:", topics)

# 2. Add one new topic to the end using .append()
topics.append("Functions")
print("After adding 'Functions':", topics)

# 3. Remove one topic using .remove()
topics.remove("Strings")
print("After removing 'Strings':", topics)

# 4. Display the final list in order with its length
print(f"\nFinal Study List ({len(topics)} topics total):")
for index, topic in enumerate(topics, start=1):
    print(f"{index}. {topic}")

# Note on Out-of-Range Index Error:
# Since there are 5 items left (indexes 0 to 4), trying to run print(topics[5])
# or print(topics[10]) raises an IndexError: list index out of range.

from pydoc_data.topics import topics
college="JJ College Of Engineering And Technology"
year=3
print("College Name:",college)
print("Year:",year)

attendance=85
if attendance>=75:
    print("You are eligible to sit for the exam.")
else:
    print("You are not eligible to sit for the exam.")

topics=["library","exam","bus pass"]
for topic in topics:
    print("Students ask about:",topic)
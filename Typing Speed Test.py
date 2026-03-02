import time

print("Typing Speed Test")
sentence = "Python programming is fun and powerful."
print("\nType this sentence exactly as shown:")
print(sentence)

input("Press Enter when you are ready...")

start_time = time.time()
typed = input("\nStart typing: ")
end_time = time.time()

time_taken = end_time - start_time
words = len(sentence.split())
wpm = (words / time_taken) * 60

print("\nTime taken:", round(time_taken, 2), "seconds")
print("Your typing speed:", round(wpm, 2), "WPM")

if typed == sentence:
    print("Accuracy: 100%")
else:
    print("Accuracy: Incorrect typing")
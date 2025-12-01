print("Hey there! I'm your friendly AI assistant. May I know your name?")
user_name = input().strip()

print(f"Great to meet you, {user_name}!")

print("So tell me, how are you doing today? (good/bad)")
feeling = input().strip().lower()

if feeling == "good":
    print("Awesome! Happy to hear you're doing well!")
elif feeling == "bad":
    print("Oh no, that's unfortunate. I hope your day turns around soon.")
else:
    print("Got it. Emotions can be complicated sometimes.")

print(f"Thanks for chatting with me, {user_name}! Have a wonderful day!")

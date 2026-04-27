from talk import speak
from listen import take_command
from ai_brain import short_answer, detailed_answer

print("Jarvis AI (Offline) is running...")

while True:
    print("Listening...")

    command = take_command()

    if command == "none":
        continue

    print("You said:", command)

    # Step 1: Give short answer
    short_response = short_answer(command)
    print("Short Answer:", short_response)
    speak(short_response)

    # Step 2: Ask if user wants more
    speak("Would you like me to explain further?")

    follow_up = take_command()

    if "yes" in follow_up:
        detailed_response = detailed_answer(command)
        print("Detailed Answer:", detailed_response)
        speak(detailed_response)
    else:
        speak("Alright.")

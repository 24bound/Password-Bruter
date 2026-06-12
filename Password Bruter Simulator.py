# Password Bruter Simulator
# Ask user for a password
# Define what characters to try (letters, numbers, symbols)
# Loop through combinations until we find a match
# Count how many attempts it took
# Calculate estimated real-world crack time
# Print a security rating

import string

password = input("Input a password to test its strength: ")
guesses = 0

alphabet = string.ascii_letters + string.digits + string.punctuation
cracked = ""

for i in range(len(password)):
    for char in alphabet:
        guesses += 1
        if char == password[i]:
            cracked += char
            print(f"Cracking: {cracked}")
            break

print ("Password was found in", guesses, "guesses.")

# Calculate estimated real-world crack time
# Assuming 1 billion guesses per second

crack_time = guesses / 1_000_000_000


# Print a security rating
charset_size = len(alphabet)
real_combinations = charset_size ** len(password)
guesses_per_second = 1_000_000_000

crack_time = real_combinations / guesses_per_second

if crack_time < 1:
    print("Security rating: Very Weak — cracked in under a second")
elif crack_time < 60:
    print("Security rating: Weak — cracked in under a minute")
elif crack_time < 3600:
    print("Security rating: Moderate — cracked in under an hour")
elif crack_time < 86400:
    print("Security rating: Strong — cracked in under a day")
else:
    print("Security rating: Very Strong — would take days or longer")

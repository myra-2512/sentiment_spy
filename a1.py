import colorama
from colorama import Fore,Style
from textblob import TextBlob

colorama.init()

print(f"{Fore.CYAN}Welcome to sentiment spy!{Style.RESET_ALL}")

user_name=input(f"Please enter your name")
if not user_name:
    user_name="mystery Agent"

conversation_history=[]

print(f"\nHello,Agent {user_name}")
print("Type a sentence and i will analyse your TextBlob and show you the sentiment.")
print(f"Type reset,history," f"or exit to quit.\n")

while True:
    user_input=input(f">>").strip()

    if not user_input:
        print(f"Please enter some text or a valid command.")
        continue

    if user_input.lower()=="exit":
        print(f"\nExiting sentiment spy.Farewell,Agent{user_name}!!")
        break

    elif user_input.lower()=="reset":
        conversation_history.clear()
        print(f"All conversation history cleared!")
        continue

    elif user_input.lower()=="history":
        if not conversation_history:
            print(f"No conversation history yet.")
        else:
              print(f"{Fore.CYAN} Conversation History:{Style.RESET_ALL}")
              for idx, (text, polarity, sentiment_type) in enumerate(conversation_history, start=1):
                # Choose color & emoji based on sentiment
                if sentiment_type == "Positive":
                    color = Fore.GREEN
                    emoji = "😊"
                elif sentiment_type == "Negative":
                    color = Fore.RED
                    emoji = "😞"
                else:
                    color = Fore.YELLOW
                    emoji = "😭"

                print(f"{idx}. {color}{emoji} {text} "
                    f"Polarity: {polarity:.2f}, {sentiment_type}{Style.RESET_ALL}")
        continue

    # Analyze sentiment
    polarity = TextBlob(user_input).sentiment.polarity
    if polarity > 0.25:
        sentiment_type = "Positive"
        color = Fore.GREEN
        emoji = "😊"
    elif polarity < -0.25:
        sentiment_type = "Negative"
        color = Fore.RED
        emoji = "😞"
    else:
        sentiment_type = "Neutral"
        color = Fore.YELLOW
        emoji = "😭"

    # Store in history
    conversation_history.append((user_input, polarity, sentiment_type))

    # Print result with color, emojis, and polarity
    print(f"{color}{emoji} {sentiment_type} sentiment detected! "
        f"Polarity: {polarity:.2f}")
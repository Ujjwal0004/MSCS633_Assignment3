from chatterbot import ChatBot
from chatterbot.trainers import ChatterBotCorpusTrainer

chatbot = ChatBot(
    'TerminalBot',
    storage_adapter='chatterbot.storage.SQLStorageAdapter',
    database_uri='sqlite:///database.sqlite3'
)

trainer = ChatterBotCorpusTrainer(chatbot)

print("Training the bot in progress... Please Wait.")
trainer.train("chatterbot.corpus.english")

print("Training complete. You can chat with bot now. Type 'exit' to stop.")

while True:
    try:
        user_input = input("User: ")
        if user_input.lower() == 'exit':
            print("Goodbye!, Have a great day.")
            break
        response = chatbot.get_response(user_input)
        print("ChatBot:", response)
    except (KeyboardInterrupt, EOFError):
        print("\nGoodbye!")
        break

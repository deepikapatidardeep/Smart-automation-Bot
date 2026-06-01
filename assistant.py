import os
import webbrowser
import requests

def start_assistant():
    print("=============================================")
    print("🤖 Python Assistant V2 Ready!")
    print("=============================================")
    
    while True:
        # Input lekar extra spaces hatana
        query = input("\nYour Command: ").lower().strip()
        
        if 'exit' in query or 'bye' in query:
            print("Chalo, milte hain baad mein! Take care. 👋")
            break
            
        elif 'youtube' in query:
            print("Opening YouTube...")
            search_term = query.replace("play", "").replace("on youtube", "").replace("search", "").strip()
            if search_term:
                webbrowser.open(f"https://www.youtube.com/results?search_query={search_term}")
            else:
                webbrowser.open("https://www.youtube.com")
                
        elif 'google' in query or 'search' in query:
            search_term = query.replace("search for", "").replace("google", "").strip()
            print(f"Searching Google for: {search_term}...")
            webbrowser.open(f"https://www.google.com/search?q={search_term}")
            
        elif 'joke' in query or 'boring' in query:
            try:
                response = requests.get("https://official-joke-api.appspot.com/random_joke").json()
                print(f"\n😂 Joke: {response['setup']}")
                print(f"👉 {response['punchline']}")
            except:
                print("\nEk programmer ne doosre se kaha: 'Mera code chal gaya!' Doosre ne kaha: 'Kaise?!' 😂")
                
        # NOTEPAD FEATURE 📝 (Check karo yeh block tumhare code mein missing tha ya spacing kharab thi)
        elif 'note' in query or 'write' in query:
            print("\n📝 Okay, batao notepad mein kya likhna hai?")
            note_text = input("Type your note here: ")
            with open("my_notes.txt", "a", encoding="utf-8") as file:
                file.write(note_text + "\n")
            print("👍 Note successfully save ho gaya 'my_notes.txt' file mein!")
                
        else:
            print("Try asking: 'search for Python', 'play lo-fi on youtube', 'tell me a joke', ya 'make a note'!")

if __name__ == "__main__":
    start_assistant()
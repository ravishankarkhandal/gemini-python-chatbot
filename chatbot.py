# ============================================
# AI CHATBOT - Python
# Banaya gaya: Google Gemini API se
# ============================================

# Step 1: Zaruri libraries import karo
import os                          # Computer ke system se kaam karne ke liye
from dotenv import load_dotenv     # .env file se API key padhne ke liye
import google.generativeai as genai # Google Gemini AI se baat karne ke liye

# Step 2: .env file load karo (API Key milegi)
load_dotenv()

# Step 3: API Key computer se uthaao
api_key = os.getenv("GEMINI_API_KEY")

# Step 4: Check karo ki API Key mili ya nahi
if not api_key:
    print("❌ Error: API Key nahi mili!")
    print("Kripya .env file mein GEMINI_API_KEY daalo")
    exit()

# Step 5: Gemini AI se connection banao aur model set karo
genai.configure(api_key=api_key)

# Step 5.1: Pehle check karo kaunse models aapke account ke liye available hain
valid_models = [m.name.replace("models/", "") for m in genai.list_models() if 'generateContent' in m.supported_generation_methods]

# Hum automatic sabse best aur naya model choose karenge
if "gemini-2.5-flash" in valid_models:
    best_model = "gemini-2.5-flash"
elif "gemini-2.0-flash" in valid_models:
    best_model = "gemini-2.0-flash"
elif "gemini-1.5-flash" in valid_models:
    best_model = "gemini-1.5-flash"
elif "gemini-pro" in valid_models:
    best_model = "gemini-pro"
elif len(valid_models) > 0:
    best_model = valid_models[0]
else:
    print("❌ Error: Aapki API key me koi bhi AI model available nahi hai.")
    exit()

# Step 5.2: Best model ke hisaab se chatbot set karo
if best_model == "gemini-pro":
    model = genai.GenerativeModel(model_name=best_model)
else:
    model = genai.GenerativeModel(
        model_name=best_model,
        system_instruction="Aap ek helpful AI assistant hain. Aap Hindi aur English dono mein jawab de sakte hain. Har sawaal ka sahi aur detailed jawab dijiye."
    )

# Step 6: Chatbot ka function banao
def chat_with_ai(user_message, history):
    """
    Yeh function user ka message Gemini ko bhejta hai
    aur Gemini ka jawab aur updated history wapas laata hai
    """
    
    # Gemini ko history ka format thoda alag chahiye hota hai (role 'user' aur 'model' hota hai)
    gemini_history = []
    for msg in history:
        role = "user" if msg["role"] == "user" else "model"
        gemini_history.append({"role": role, "parts": [msg["content"]]})
        
    # Naya message format me add karo
    gemini_history.append({"role": "user", "parts": [user_message]})
    
    # Gemini API ko call karo
    response = model.generate_content(gemini_history)
    
    # Gemini ka jawab uthaao
    assistant_message = response.text
    
    # History update karo apni purani list ke format mein
    updated_history = history + [
        {"role": "user", "content": user_message},
        {"role": "assistant", "content": assistant_message}
    ]
    
    # Naya jawab aur updated history return karo
    return assistant_message, updated_history

# Step 7: Main program — yahan chatbot chalta hai
def main():
    """
    Main function — program yahan se shuru hota hai
    """
    
    # Welcome message print karo
    print("=" * 50)
    print("🤖  AI CHATBOT - Powered by Google Gemini")
    print("=" * 50)
    print("Namaste! Main aapka AI assistant hoon.")
    print("Koi bhi sawaal poochh sakte hain.")
    print("Band karne ke liye 'quit' ya 'exit' likho.")
    print("=" * 50)
    print()
    
    # Conversation history store karne ke liye list
    # (Yeh list ab 'main' function ke andar hai)
    conversation_history = []
    
    # Infinite loop — chatbot tab tak chalta rahega jab tak quit na karo
    try:
        while True:
            
            # User se input lo
            user_input = input("Aap: ").strip()
            
            # Agar kuch nahi likha toh dobara pucho
            if not user_input:
                print("Kuch likhiye na... 😊")
                continue
            
            # Agar "quit" ya "exit" likha toh band karo
            if user_input.lower() in ["quit", "exit", "band karo", "bye"]:
                print("\n🙏 Alvida! Phir milenge!")
                break
            
            # AI se jawab maango
            print("\n🤖 AI soch raha hai...")
            
            try:
                # Chat function call karo
                response, conversation_history = chat_with_ai(user_input, conversation_history)
    
                # Jawab print karo
                print(f"\nChatbot: {response}")
                print()
                
            except Exception as e:
                # Agar koi error aaye toh batao
                print(f"\n❌ Error: {e}")
                print("Dobara try karo.\n")
                
    except KeyboardInterrupt:
        # Agar user Ctrl+C dabaye toh bina error dikhaye band karo
        print("\n\n🙏 Program band kiya gaya. Alvida!")

# Step 8: Program shuru karo
if __name__ == "__main__":
    main()
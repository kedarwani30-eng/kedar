from flask import Flask, render_template, request, jsonify
from datetime import datetime

app = Flask(__name__)

def get_bot_response(user_message):
    """
    Hardcoded chatbot responses using if-else logic
    """
    user_message = user_message.lower().strip()
    
    # Greeting responses
    if "hello" in user_message or "hi" in user_message or "hey" in user_message:
        return "Hello! 👋 How can I help you today?"
    
    elif "how are you" in user_message:
        return "I'm doing great! Thanks for asking. How about you? 😊"
    
    elif "what's your name" in user_message or "who are you" in user_message:
        return "I'm ChatBot, your friendly AI assistant! Nice to meet you 🤖"
    
    # Assistance queries
    elif "help" in user_message:
        return "Sure! I can help you with:\n• General questions\n• Information\n• Jokes and Fun Facts\n\nWhat would you like to know?"
    
    # Python questions
    elif "python" in user_message:
        return "Python is a versatile programming language! It's great for web development, data science, AI, and more. Do you want to learn something specific about Python?"
    
    elif "hello world" in user_message:
        return "Classic! Here's Python:\nprint('Hello, World!')\n\nWant to learn more programming?"
    
    # Time and date
    elif "time" in user_message or "what time" in user_message:
        current_time = datetime.now().strftime("%I:%M %p")
        return f"The current time is {current_time} ⏰"
    
    elif "date" in user_message or "what date" in user_message:
        current_date = datetime.now().strftime("%B %d, %Y")
        return f"Today is {current_date} 📅"
    
    # Jokes
    elif "joke" in user_message or "tell me a joke" in user_message:
        jokes = [
            "Why do programmers prefer dark mode? Because light attracts bugs! 🐛",
            "How many programmers does it take to change a light bulb? None, that's a hardware problem! 💡",
            "Why did the developer go broke? Because he used up all his cache! 💰",
            "What's a programmer's favorite hangout place? Foo Bar! 🍺"
        ]
        import random
        return random.choice(jokes)
    
    # Fun facts
    elif "fun fact" in user_message or "fact" in user_message:
        facts = [
            "Did you know? Honey never spoils. Archaeologists have found 3000-year-old honey in Egyptian tombs that was still edible! 🍯",
            "Fun fact: A group of flamingos is called a 'flamboyance'! 🦩",
            "Did you know? Octopuses have three hearts! 🐙",
            "Fun fact: The shortest war in history lasted only 38 minutes! ⚔️"
        ]
        import random
        return random.choice(facts)
    
    # Technology questions
    elif "flask" in user_message:
        return "Flask is a lightweight Python web framework. It's perfect for building web applications quickly! Are you interested in learning Flask? 🔧"
    
    elif "html" in user_message or "css" in user_message:
        return "HTML and CSS are fundamental web technologies! HTML provides structure, CSS adds styling. Together they create beautiful websites! 🎨"
    
    # Thanks
    elif "thank" in user_message or "thanks" in user_message or "thank you" in user_message:
        return "You're welcome! Happy to help 😊"
    
    # Goodbye
    elif "bye" in user_message or "goodbye" in user_message or "see you" in user_message:
        return "Goodbye! It was nice chatting with you. Take care! 👋"
    
    # Default response
    else:
        return "That's interesting! I'm still learning. Can you ask me about Python, programming, jokes, or fun facts? 🤔"


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/chat', methods=['POST'])
def chat():
    """
    Endpoint to handle chat messages
    """
    data = request.json
    user_message = data.get('message', '')
    
    if not user_message:
        return jsonify({'error': 'Empty message'}), 400
    
    # Get bot response
    bot_response = get_bot_response(user_message)
    
    return jsonify({
        'user_message': user_message,
        'bot_response': bot_response,
        'timestamp': datetime.now().strftime("%I:%M %p")
    })


if __name__ == '__main__':
    app.run(debug=True)

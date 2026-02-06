"""
Prompt templates for different LLM models and tones
Alag-alag LLM models aur tones ke liye prompt templates
"""

def get_prompt_for_model(model_name: str, paragraph: str) -> str:
    """
    Get the appropriate prompt for a given model and paragraph
    Diye gaye model aur paragraph ke liye sahi prompt prapt karein
    """
    base_prompt = """You are a {tone}. Your task is to expand and elaborate on the following cybersecurity text in two ways:

1. EXPANDED ENGLISH: Provide a detailed, expanded version in English that adds depth, context, and clarity while maintaining technical accuracy.

2. EXPANDED HINGLISH: Provide a detailed, expanded version in Hinglish (Hindi-English hybrid) where:
   - Technical cybersecurity terms English mein rahein
   - Explanations aur connectors Hindi mein ho
   - Flow aur natural hybrid language style maintain karein
   - Sabhi proper nouns, technical terms, aur domain-specific vocabulary English mein rakhna
   - Example: "Firewall ek security system hai jo network traffic ko monitor karta hai"
   
Original Text: {paragraph}

Please provide BOTH versions clearly labeled. Make sure the expansions are substantial (2-3x the original length) while staying accurate."""

    # Model-specific tones - Model-specific tones
    tones = {
        "llama3": "professional cybersecurity analyst",
        "mistral": "friendly conversational explainer", 
        "phi3": "deep academic researcher"
    }
    
    tone = tones.get(model_name, "cybersecurity expert")
    
    # Hinglish-specific instructions - Hinglish-specific instructions
    hinglish_instructions = """
    
HINGLISH GUIDELINES:
1. Technical terms English mein rakhna (firewall, encryption, malware, etc.)
2. Explanations Hindi mein dena
3. Natural Hinglish flow maintain karna
4. Complex concepts ko simple Hinglish examples ke saath samjhana
5. "Karna", "hota hai", "hain" jaise Hindi connectors ka use karna
6. Mixed sentences use karna: "SQL injection ek technique hai jo..."
7. Code examples aur commands original English mein rakhna"""
    
    full_prompt = base_prompt.format(tone=tone, paragraph=paragraph) + hinglish_instructions
    
    return full_prompt

def get_hinglish_examples() -> str:
    """
    Provide examples of good Hinglish for reference
    Reference ke liye ache Hinglish examples provide karein
    """
    examples = """
GOOD HINGLISH EXAMPLES:
1. "Authentication ek process hai jisme user ki identity verify ki jaati hai."
2. "Encryption data ko secure karne ka tarika hai jisme plain text ko cipher text mein convert kiya jata hai."
3. "Firewall network security ka important component hai jo unauthorized access ko block karta hai."
4. "Phishing attack ek type ka social engineering attack hai jisme attacker sensitive information steal karne ki koshish karta hai."
5. "VPN (Virtual Private Network) ek secure connection establish karta hai public network par, jisse data encryption ke saath safely transmit hota hai."
6. "Nmap mein bahut sari commands hoti hain jaise `nmap -sS` stealth scan ke liye use hoti hai."
7. "SQL injection attack database ko compromise karne ke liye use hota hai."
8. "Mujhe Delhi jana hai. (I want to go to Delhi)"
9. "Yeh project complete karna hai. (We need to complete this project)"
10. "Data backup regularly lena chahiye. (We should take data backup regularly)"
"""
    return examples
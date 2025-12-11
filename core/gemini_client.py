# import google.generativeai as genai
# from config import Config

# genai.configure(api_key=Config.GEMINI_API_KEY)

# def generate_response(prompt, context):
#     try:
#         model = genai.GenerativeModel('gemini-1.5-flash')  # Free tier model
#         full_prompt = f"Context: {' '.join(context)}\nPrompt: {prompt}"
#         response = model.generate_content(full_prompt)
#         return response.text
#     except Exception as e:
#         print(f"Error generating response: {e}")
#         return "Sorry, I couldn't generate a response."


from openai import OpenAI
import os

def generate_response(prompt, context):
    try:
        # Build final prompt
        full_prompt = f"Context: {' '.join(context)}\nQuestion: {prompt}"

        client = OpenAI(
            base_url="https://router.huggingface.co/v1",
            api_key=os.getenv("HUGGINGFACE_API_KEY"),   
        )

        completion = client.chat.completions.create(
            model="Qwen/Qwen2.5-7B-Instruct",
            messages=[
                {
                    "role": "user",
                    "content": full_prompt
                }
            ],
            temperature=0.7,
            max_tokens=200,
            top_p=0.95
        )

        return completion.choices[0].message.content

    except Exception as e:
        print(f"Error generating response: {e}")
        return "Sorry, I couldn't generate a response."

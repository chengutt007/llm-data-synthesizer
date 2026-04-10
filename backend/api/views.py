import os
import json
import re
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

def extract_json_from_text(text):
    """Robustly extract the first JSON object from a model response."""
    # Strip markdown code fences
    text = re.sub(r'```(?:json)?', '', text).strip()
    # Find the first { ... } block
    match = re.search(r'\{.*\}', text, re.DOTALL)
    if match:
        return json.loads(match.group())
    raise ValueError("No valid JSON object found in model response.")

DATA_FILE_PATH = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'data.json')

def get_openai_client():
    api_key = os.getenv("CEREBRAS_API_KEY")
    if not api_key:
        raise ValueError("CEREBRAS_API_KEY is not set in the .env file")
    return OpenAI(api_key=api_key, base_url="https://api.cerebras.ai/v1")

def load_data():
    if not os.path.exists(DATA_FILE_PATH):
        return []
    try:
        with open(DATA_FILE_PATH, 'r') as f:
            return json.load(f)
    except json.JSONDecodeError:
        return []

def save_data(data):
    with open(DATA_FILE_PATH, 'w') as f:
        json.dump(data, f, indent=4)

@csrf_exempt
def extract_data(request):
    if request.method == 'POST':
        try:
            body = json.loads(request.body)
            prompt = body.get('prompt', '')

            if not prompt:
                return JsonResponse({'error': 'No prompt provided'}, status=400)

            client = get_openai_client()
            
            response = client.chat.completions.create(
                model="llama3.1-8b",
                messages=[
                    {
                        "role": "system",
                        "content": "You are a helpful data extraction assistant. Extract the valuable entities from the user's prompt as a JSON object. Ensure the output is valid JSON and wrap your final response in {}."
                    },
                    {
                        "role": "user",
                        "content": prompt
                    }
                ]
            )
            
            content = response.choices[0].message.content
            extracted_json = extract_json_from_text(content)
            
            # Save logic
            current_data = load_data()
            current_data.append(extracted_json)
            save_data(current_data)
            
            return JsonResponse({'message': 'Data extracted and saved.', 'data': extracted_json})

        except Exception as e:
            return JsonResponse({'error': str(e)}, status=500)
    
    return JsonResponse({'error': 'Only POST requests allowed'}, status=405)

@csrf_exempt
def query_data(request):
    if request.method == 'POST':
        try:
            body = json.loads(request.body)
            question = body.get('question', '')
            
            if not question:
                return JsonResponse({'error': 'No question provided'}, status=400)

            client = get_openai_client()
            current_data = load_data()

            context = json.dumps(current_data, indent=2)

            response = client.chat.completions.create(
                model="llama3.1-8b",
                messages=[
                    {
                        "role": "system",
                        "content": f"You are a helpful assistant. Use the following structured JSON data to answer the user's question:\n\n{context}"
                    },
                    {
                        "role": "user",
                        "content": question
                    }
                ]
            )

            answer = response.choices[0].message.content
            return JsonResponse({'answer': answer})

        except Exception as e:
            return JsonResponse({'error': str(e)}, status=500)

    return JsonResponse({'error': 'Only POST requests allowed'}, status=405)

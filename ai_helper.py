from openai import OpenAI
import os

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def generate_dockerfile(project_type):
    prompt = f"Generate a Dockerfile for {project_type} project. Only return code."

    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[{"role": "user", "content": prompt}]
        )
        return response.choices[0].message.content
    except:
        return f"# Fallback Dockerfile for {project_type}"
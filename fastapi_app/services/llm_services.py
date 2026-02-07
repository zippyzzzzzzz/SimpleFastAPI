from openai import OpenAI
import os

client = OpenAI(
    api_key=os.environ.get('API_KEY'),
    base_url="https://gen.ai.kku.ac.th/api/v1"
)

def generate_report(results):

    defect_text = ", ".join([f"{r['label']} (probability {r['confidence']:.2f}%)" for r in results])

    prompt = f"""
    PCB defects detected:
    {defect_text}

    Explain:
    - possible causes
    - recommended inspection steps
    """

    print(prompt)

    response = client.chat.completions.create(
        model="gemini-2.5-flash-lite",
        messages=[
            {"role": "system", "content": "You are a PCB manufacturing defect analysis assistant."},
            {"role": "user", "content": prompt}
        ],
        stream=False
    )

    return response.choices[0].message.content

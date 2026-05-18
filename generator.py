from openai import OpenAI

def generate_notes(context, api_key):
    client = OpenAI(api_key=api_key)

    prompt = f"""
Convert this into structured notes:

{context}

Give:
## Summary
A short, clear summary of the content.

## Key Points
The main points in bullet form.

## Important Concepts
Important terms or concepts with short explanations.

## How to Remember It Easily
Simple point-wise memory tips, mnemonics, or easy recall points.
"""

    response = client.responses.create(
        model="gpt-4o-mini",
        input=prompt
    )

    return response.output_text

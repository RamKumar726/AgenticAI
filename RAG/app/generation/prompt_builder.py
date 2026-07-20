

def build_prompt(question , system_prompt, context):
    return f""" {system_prompt}

    Context:
    {context}

    Question:
    {question}"""
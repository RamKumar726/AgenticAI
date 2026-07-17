

def build_prompt(question , context):
    return f"""Answer the question using ONLY the context below.
    If the answer is not present in the context, say "I don't know based on the provided document."

    Context:
    {context}

    Question:
    {question}"""
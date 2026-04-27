import ollama

def short_answer(question):
    response = ollama.chat(
        model='llama3',
        messages=[
            {
                'role': 'system',
                'content': 'Answer briefly in 2 to 3 lines only.'
            },
            {
                'role': 'user',
                'content': question
            }
        ]
    )
    return response['message']['content']


def detailed_answer(question):
    response = ollama.chat(
        model='llama3',
        messages=[
            {
                'role': 'system',
                'content': 'Give a detailed explanation in simple language.'
            },
            {
                'role': 'user',
                'content': question
            }
        ]
    )
    return response['message']['content']

import subprocess

question = input("You: ")

prompt = f"""
Give a short answer in 2-3 lines.

Question:
{question}
"""

result = subprocess.run(
    ["ollama", "run", "llama3.2", prompt],
    capture_output=True,
    text=True
)

print("\nLakshu AI:")
print(result.stdout)
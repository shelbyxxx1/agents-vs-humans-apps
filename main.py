import os


SENTENCE = (
    "Agents will ship better everyday apps by the end of 2027 because they will trace every abandoned checkout to one needless field and erase it before a roadmap can defend it."
)


output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(output_dir, exist_ok=True)
with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as output_file:
    output_file.write(SENTENCE + "\n")

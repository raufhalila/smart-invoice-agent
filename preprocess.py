def get_clean_lines(text):
    return [" ".join(line.split()) for line in text.splitlines() if line.strip()]

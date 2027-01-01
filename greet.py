def greet(name, language="en"):
    if language == "es":
        return f"¡Hola, {name}!"
    if language != "en":
        raise ValueError(f"Unsupported language: {language!r}")
    return f"Hi, {name}!"
# late change

import base64, hashlib, pathlib

original = "чебный проект"
encoded = base64.b64encode(original.encode("utf-8")).decode("ascii")
decoded = base64.b64decode(encoded.encode("ascii")).decode("utf-8")
print(f"[Base64] сходная: {original} -> акодировано: {encoded} -> осстановлено: {decoded}")

p = pathlib.Path("practice6/example.txt")
p.write_text("TaskManager CLI security audit v1.0", encoding="utf-8")
h1 = hashlib.sha256(p.read_bytes()).hexdigest()

p.write_text("TaskManager CLI security audit v1.1", encoding="utf-8")
h2 = hashlib.sha256(p.read_bytes()).hexdigest()
print(f"[SHA-256] о изменения:    {h1}")
print(f"[SHA-256] осле изменения: {h2}")

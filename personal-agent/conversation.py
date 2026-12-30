"""Local conversational prototype. Rule-based, not a neural model."""
import json
import os
from pathlib import Path
import tempfile
from retrieval import retrieve
from llm import chat, ModelError

def load(path):
    if not path.exists():
        return {"facts": {}, "feedback": []}
    data = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict) or not isinstance(data.get("facts"), dict) or not isinstance(data.get("feedback"), list):
        raise ValueError("Invalid memory format; existing file was not changed")
    return data

def save(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp = tempfile.mkstemp(dir=path.parent)
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
        os.replace(tmp, path)
    finally:
        if os.path.exists(tmp):
            os.unlink(tmp)

def respond(message, data):
    message = message.strip()
    if message.startswith("/remember "):
        key, sep, value = message[10:].partition("=")
        if not sep or not key.strip() or not value.strip():
            return "اكتب: /remember key=value", False
        data["facts"][key.strip()] = value.strip()
        return "حفظت المعلومة محلياً.", True
    if message == "/memory":
        return json.dumps(data["facts"], ensure_ascii=False, indent=2), False
    if message.startswith("/forget "):
        key = message[8:].strip()
        if key in data["facts"]:
            del data["facts"][key]
            return "حذفت المعلومة من الذاكرة المحلية.", True
        return "ما لقيت هالمعلومة.", False
    if message.startswith("/feedback "):
        value = message[10:].strip()
        if not value:
            return "اكتب ملاحظتك بعد الأمر.", False
        data["feedback"].append(value)
        return "حفظت ملاحظتك للمراجعة؛ ما عدلت النموذج تلقائياً.", True
    if message == "/feedback":
        return json.dumps(data["feedback"], ensure_ascii=False, indent=2), False
    if message.startswith("/recall "):
        query = message[8:].strip().lower()
        matches = {k: v for k, v in data["facts"].items()
                   if query and (query in k.lower() or query in str(v).lower())}
        return json.dumps(matches, ensure_ascii=False, indent=2) if matches else "ما لقيت معلومة مطابقة.", False
    if message.startswith("/search "):
        matches = retrieve(message[8:], data["facts"])
        return json.dumps(dict(matches), ensure_ascii=False, indent=2) if matches else "ما لقيت معلومات مطابقة.", False
    if message == "/question":
        return "شو أهم تفضيل عندك لازم آخده بعين الاعتبار لما أختار وظيفة؟", False
    if message == "/help":
        return "/remember key=value | /memory | /recall text | /search text | /question | /forget key | /feedback text | /feedback | /exit", False
    return "أنا نموذج أولي بقواعد، مو نموذج لغوي بعد. شو المعلومة أو التفضيل اللي بدك تعلّمني ياه؟ اكتب /help.", False

def main():
    path = Path(os.environ.get("AGENT_MEMORY_FILE", str(Path.home() / ".personal-agent" / "memory.json")))
    data = load(path)
    print("Local agent prototype. /help for commands; /exit to quit.")
    history = []
    pending = None
    while True:
        try:
            msg = input("> ").strip()
        except (EOFError, KeyboardInterrupt):
            break
        if msg == "/exit":
            break
        if msg.startswith("/plan "):
            from task_planner import plan
            try:
                pending = plan(msg[6:], data["facts"])
                print(json.dumps(pending, ensure_ascii=False, indent=2))
                print("لإنشاء مسودة خطوة: /run 1 (موافقة صريحة)")
            except (ModelError, ValueError) as exc:
                print(exc)
            continue
        if msg.startswith("/run "):
            from task_planner import execute_step
            try:
                if not pending:
                    raise ValueError("أنشئ خطة أولاً باستخدام /plan")
                index = int(msg[5:]) - 1
                if not 0 <= index < len(pending["steps"]):
                    raise ValueError("رقم خطوة غير صالح")
                print(execute_step(pending, index, data["facts"], approved=True))
            except (ModelError, ValueError, RuntimeError) as exc:
                print(exc)
            continue
        if msg == "/help":
            print("/plan goal | /run 1 : تخطيط وتنفيذ مسودة نصية بعد الموافقة")

        if not msg.startswith("/") and msg:
            try:
                answer = chat(msg, data["facts"], history)
                history.extend([{"role": "user", "content": msg}, {"role": "assistant", "content": answer}])
                history = history[-12:]
            except ModelError as exc:
                answer = str(exc)
            print(answer)
            continue
        answer, changed = respond(msg, data)
        if changed:
            save(path, data)
        print(answer)

if __name__ == "__main__":
    main()

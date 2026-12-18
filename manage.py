"""Small admin commands.

  python manage.py set-password      غيّر كلمة سر الدخول
  python manage.py backup            نسخة احتياطية من كل الاختبارات في ملف JSON
  python manage.py import FILE.json  رجّع نسخة احتياطية
"""
import getpass
import json
import os
import sys
import time
from werkzeug.security import generate_password_hash
from chromamind import create_app, db

DATA = os.environ.get("CHROMAMIND_DATA", os.path.join(os.path.dirname(os.path.abspath(__file__)), "data"))


def set_password():
    pw = getpass.getpass("كلمة السر الجديدة: ")
    if len(pw) < 6:
        sys.exit("كلمة السر لازم 6 حروف على الأقل.")
    if pw != getpass.getpass("اكتبها تاني: "):
        sys.exit("الكلمتين مش زي بعض.")
    create_app()  # makes sure config.json exists
    path = os.path.join(DATA, "config.json")
    with open(path, encoding="utf-8") as f:
        cfg = json.load(f)
    cfg["password_hash"] = generate_password_hash(pw)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(cfg, f)
    print("تمام، كلمة السر اتغيّرت.")


def backup():
    app = create_app()
    with app.app_context():
        tests = db.all_tests()
    name = time.strftime("chromamind-backup-%Y%m%d-%H%M.json")
    with open(name, "w", encoding="utf-8") as f:
        json.dump({"app": "ChromaMind", "tests": tests}, f, ensure_ascii=False)
    print(f"اتحفظ {len(tests)} اختبار في {name}")


def restore(path):
    app = create_app()
    with open(path, encoding="utf-8") as f:
        data = json.load(f)
    with app.app_context():
        for t in data.get("tests", []):
            db.save_test(t)
    print(f"رجع {len(data.get('tests', []))} اختبار.")


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else ""
    if cmd == "set-password":
        set_password()
    elif cmd == "backup":
        backup()
    elif cmd == "import" and len(sys.argv) > 2:
        restore(sys.argv[2])
    else:
        print(__doc__)

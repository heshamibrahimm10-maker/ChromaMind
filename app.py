"""ChromaMind — run the system with:  python app.py"""
import os
from chromamind import create_app

app = create_app()

if __name__ == "__main__":
    port = int(os.environ.get("PORT", "5000"))
    host = os.environ.get("HOST", "127.0.0.1")
    print(f"\n  ChromaMind يعمل الآن:  http://{host}:{port}\n  لينك الاختبار للناس:  http://{host}:{port}/t\n")
    app.run(host=host, port=port, debug=False)

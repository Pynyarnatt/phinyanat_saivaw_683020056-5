# phinyanat_saivaw_683020056-5

สร้างและเปิดใช้งาน virtual environment ก่อนติดตั้ง dependencies เพื่อให้ติดตั้ง
แพ็กเกจลงใน Python environment เดียวกับที่ใช้รันสคริปต์:

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

จากนั้นรัน SQL query ได้ เช่น:

```bash
python scripts/query.py "SELECT table_name, table_type FROM information_schema.tables WHERE table_schema = 'main_staging' ORDER BY table_name"

```
มีแฟนแล้ว

# phinyanat_saivaw_683020056-5

สร้างและเปิดใช้งาน virtual environment ก่อนติดตั้ง dependencies เพื่อให้ติดตั้ง
แพ็กเกจลงใน Python environment เดียวกับที่ใช้รันสคริปต์

### Windows (PowerShell)

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

### macOS/Linux

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

## รัน dbt

ฐานข้อมูล `northwind_dw.duckdb` มีตารางต้นทางใน schema `raw` อยู่แล้ว รันคำสั่งจาก
โฟลเดอร์โปรเจกต์:

หลังเปิดใช้งาน virtual environment แล้ว ให้ใช้คำสั่งต่อไปนี้ได้ทั้ง PowerShell
และ Bash:

```bash
python -m dbt.cli.main debug
python -m dbt.cli.main run
python -m dbt.cli.main test
```

ถ้าใช้ Bash อย่าใช้ path แบบ PowerShell (`.\...`) เพราะ `\` จะถูก Bash มองเป็น
escape character

ถ้าต้องการโหลดตาราง `raw` ใหม่จากไฟล์ CSV ให้รัน `python scripts/load_raw.py`
ก่อน `python -m dbt.cli.main run` สคริปต์นี้แทนที่เฉพาะตาราง `raw` ด้วยข้อมูลจาก
`data/` และไม่ลบโมเดล dbt ใน schema `main_staging` หรือ `main_warehouse`

จากนั้นรัน SQL query ได้ เช่น:

```bash
python scripts/query.py "SELECT table_name, table_type FROM information_schema.tables WHERE table_schema = 'main_staging' ORDER BY table_name"
```

## รัน Streamlit app

แอป `app2.py` อ่านรายชื่อตารางและข้อมูลตัวอย่างจาก schema `main_warehouse`
ในไฟล์ `northwind_dw.duckdb` โดยเชื่อมต่อแบบอ่านอย่างเดียว:

```bash
python -m streamlit run app2.py
```


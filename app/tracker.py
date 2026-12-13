
import sqlite3, pathlib
DB=pathlib.Path(__file__).parent.parent/"tracker.db"
STATUSES=["discovered","shortlisted","prepared","awaiting_approval","submitted","interview","follow_up","rejected","offer"]
def init():
    c=sqlite3.connect(DB); c.execute("""CREATE TABLE IF NOT EXISTS applications
    (id INTEGER PRIMARY KEY, title TEXT, employer TEXT, location TEXT, salary TEXT, email TEXT, phone TEXT,
     url TEXT, posted TEXT, score INTEGER, status TEXT, applied_on TEXT, follow_up TEXT, notes TEXT)"""); c.commit(); return c
def add(job,score,status="shortlisted"):
    c=init(); c.execute("INSERT INTO applications(title,employer,location,salary,email,phone,url,posted,score,status) VALUES(?,?,?,?,?,?,?,?,?,?)",
    (job.get("title"),job.get("agency"),job.get("location"),job.get("pay"),job.get("email"),job.get("phone"),job.get("url"),job.get("posted"),score,status)); c.commit()
def list_all():
    c=init(); c.row_factory=sqlite3.Row; return [dict(r) for r in c.execute("SELECT * FROM applications ORDER BY score DESC")]

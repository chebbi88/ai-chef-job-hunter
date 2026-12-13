
import sys, pathlib; sys.path.insert(0,str(pathlib.Path(__file__).parent.parent))
from hunter import score
def test_strong():
    s,f=score({"title":"Private Chef","location":"New York","pay_max":180000,"email":"a@b.com","phone":"123","description":"Mediterranean healthy dietary"})
    assert s>=70 and not f
def test_uk_excluded():
    s,f=score({"title":"Private Chef","location":"London, UK","pay_max":180000})
    assert any("UK" in x for x in f)
def test_no_phone_flagged():
    s,f=score({"title":"Private Chef","pay_max":120000,"email":"a@b.com"})
    assert any("phone" in x for x in f)

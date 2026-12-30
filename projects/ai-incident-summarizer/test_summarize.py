from summarize import summarize
def test_s(): assert 'a@b.com' not in summarize('mail a@b.com down\ndetail')

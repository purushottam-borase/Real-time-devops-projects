from check import verdict
def test_ok(): assert verdict(200,100)
def test_slow(): assert not verdict(200,5000)

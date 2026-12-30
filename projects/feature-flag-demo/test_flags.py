from flags import enabled
def test_full(): assert enabled('x','u1',100)
def test_off(): assert not enabled('x','u1',0)

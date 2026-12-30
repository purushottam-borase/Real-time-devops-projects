from migrate import plan
def test_plan(): assert len(plan(set()))==1 and plan({'001'})==[]

from handler import expired
def test_e(): assert expired([{'age_days':40},{'age_days':1}],30)==[{'age_days':40}]

MIGRATIONS=[('001','CREATE TABLE t(id int)','DROP TABLE t')]
def plan(applied): return [m for m in MIGRATIONS if m[0] not in applied]

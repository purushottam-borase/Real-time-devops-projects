def expired(snapshots, max_age_days):
    return [s for s in snapshots if s['age_days']>max_age_days and not s.get('keep')]
def handler(event, context=None):
    return {'would_delete': expired(event.get('snapshots',[]), event.get('max_age_days',30)), 'dry_run': True}

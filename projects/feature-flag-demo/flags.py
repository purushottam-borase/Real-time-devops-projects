def enabled(flag, user_id, rollout):
    return (hash((flag,user_id)) % 100) < rollout

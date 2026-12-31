def canonical_preference_pairs(records):
    pairs=[]
    for rec in records:
        c=sorted(rec['candidates'],key=lambda x:x['rank'])
        for i,a in enumerate(c):
            for b in c[i+1:]:
                pairs.append({'prompt_id':rec['prompt_id'],'winner_id':a['id'],'loser_id':b['id']})
    return {'pairs':pairs}
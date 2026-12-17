import argparse,ipaddress,json
def validate(records):
    errors=[];seen=set();names={x['name'].lower().rstrip('.') for x in records}
    for r in records:
        name=r['name'].lower().rstrip('.');kind=r['type'].upper();value=r['value']
        key=(name,kind,value)
        if key in seen:errors.append(f'Duplicate: {key}')
        seen.add(key)
        if kind in ('A','AAAA'):
            try:
                if ipaddress.ip_address(value).version!=(4 if kind=='A' else 6):raise ValueError()
            except ValueError:errors.append(f'Invalid {kind}: {value}')
        if kind=='MX' and value.split()[-1].lower().rstrip('.') not in names:errors.append(f'MX target absent from inventory: {value}')
    return errors
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('file');a=p.parse_args();print(json.dumps(validate(json.load(open(a.file))),indent=2))

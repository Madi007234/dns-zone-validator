import ipaddress
from collections import defaultdict
def normalize(name):
    return name.lower().rstrip(".")
def analyze(data):
    zone=normalize(data["zone"]);records=data["records"];groups=defaultdict(set);seen=set();rows=[];aliases={};address_names=set();rrset_ttls=defaultdict(set)
    def finding(name,kind,code,detail):rows.append({"name":name,"type":kind,"rule":code,"detail":detail})
    for r in records:
        name=normalize(r["name"]);kind=r["type"].upper();value=r["value"].strip();ttl=r["ttl"]
        if name!=zone and not name.endswith("."+zone):finding(name,kind,"OUTSIDE_ZONE","Owner is outside declared zone")
        if type(ttl) is not int or not 0<=ttl<=2147483647:finding(name,kind,"INVALID_TTL","TTL outside valid integer range")
        else:rrset_ttls[name,kind].add(ttl)
        key=(name,kind,value)
        if key in seen:finding(name,kind,"DUPLICATE","Duplicate record")
        seen.add(key);groups[name].add(kind)
        if kind in ("A","AAAA"):
            try:
                if ipaddress.ip_address(value).version!=(4 if kind=="A" else 6):raise ValueError()
                address_names.add(name)
            except ValueError:finding(name,kind,"INVALID_ADDRESS","Address does not match record type")
        elif kind=="CNAME":
            if name in aliases and aliases[name]!=normalize(value):finding(name,kind,"MULTIPLE_CNAME","Conflicting alias targets")
            aliases[name]=normalize(value)
    for (name,kind),ttls in sorted(rrset_ttls.items()):
        if len(ttls)>1:
            values=", ".join(map(str,sorted(ttls)))
            finding(name,kind,"INCONSISTENT_RRSET_TTL",f"Records in this set use different TTLs: {values}")
    for name,kind,value in sorted(seen):
        if kind=="MX":
            parts=value.split()
            if len(parts)!=2 or not parts[0].isdigit() or not 0<=int(parts[0])<=65535:finding(name,kind,"INVALID_MX","Expected priority and target")
            else:
                target=normalize(parts[1])
                if (target==zone or target.endswith("."+zone)) and target not in address_names:finding(name,kind,"MISSING_MX_TARGET","Internal target lacks A/AAAA")
    for name,target in aliases.items():
        if len(groups[name])>1:finding(name,"CNAME","CNAME_CONFLICT","Alias coexists with another record type")
        visited={name}
        while target in aliases:
            if target in visited:finding(name,"CNAME","CYCLE","Alias chain loops");break
            visited.add(target);target=aliases[target]
    return {"summary":f"Offline lint of {len(records)} records in {zone}.","rows":rows,"metrics":{"records":len(records),"owners":len(groups),"findings":len(rows)},"actionable":len(rows)}

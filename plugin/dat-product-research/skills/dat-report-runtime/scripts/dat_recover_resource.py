#!/usr/bin/env python3
"""Recover original DAT resource bytes from independent text parts; never execute them."""
import argparse,base64,hashlib,json,pathlib,zlib,sys
P=pathlib.Path
INDEX_HASH="7972624f86aaf2b6bc3845c9316b925ffd9e11e13d143701aa50ddf10048d9b7"
def sha(b):return hashlib.sha256(b).hexdigest()
def recover(index,parts,target,root):
 raw=P(index).read_bytes()
 if sha(raw)!=INDEX_HASH:raise ValueError('INDEX_HASH_MISMATCH')
 item=json.loads(raw)[target]; chunks=[]
 for part in item['parts']:
  name=part['name']; p=P(parts)/name
  if not p.is_file() or p.is_symlink():raise ValueError('PART_MISSING: '+name)
  b=p.read_bytes()
  if len(b)!=part['bytes'] or sha(b)!=part['sha256']:raise ValueError('PART_HASH_MISMATCH: '+name)
  chunks.append(b)
 data=zlib.decompress(base64.b64decode(b''.join(chunks),validate=True))
 if len(data)!=item['bytes'] or sha(data)!=item['sha256']:raise ValueError('RESOURCE_HASH_MISMATCH')
 root=P(root).resolve(); out=root/item['path']
 if not out.resolve().is_relative_to(root):raise ValueError('UNSAFE_PATH')
 out.parent.mkdir(parents=True,exist_ok=True)
 with out.open('xb') as f:f.write(data)
 return {'status':'RECOVERED_NOT_EXECUTED','resource':target,'path':str(out),'sha256':sha(data)}
def main():
 p=argparse.ArgumentParser();p.add_argument('--index',required=True);p.add_argument('--parts',required=True);p.add_argument('--target',choices=['engineering','coverage','logo'],required=True);p.add_argument('--root',required=True);a=p.parse_args()
 try:print(json.dumps(recover(a.index,a.parts,a.target,a.root)));return 0
 except (ValueError,KeyError,OSError,zlib.error) as e:print(json.dumps({'status':'BLOCKED','reason':str(e)}));return 2
if __name__=='__main__':sys.exit(main())

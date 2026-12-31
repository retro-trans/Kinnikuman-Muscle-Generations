"""Decode the VCDIFF subset used by local KMG patches."""
def apply(original,patch):
 from io import BytesIO
 def num(stream):
  v=0
  while True:
   x=stream.read(1)[0]
   v=v*128+x%128
   if x<128:return v
 f=BytesIO(patch)
 assert f.read(5)==bytes.fromhex('d6c3c40000')
 result=bytearray()
 while f.tell()<len(patch):
  assert f.read(1)==bytes([1])
  segment,base,length=num(f),num(f),num(f)
  assert len(result)==base and base+segment<=len(original)
  stop=f.tell()+length
  size=num(f)
  assert size==segment and f.read(1)==bytes(1)
  lengths=[num(f) for _ in range(3)]
  data,ops,addresses=[BytesIO(f.read(n)) for n in lengths]
  while op:=ops.read(1):
   n=num(ops)
   if op==bytes([19]):
    p=num(addresses)
    assert p+n<=segment
    result.extend(original[base+p:base+p+n])
   elif op==bytes([1]):result.extend(data.read(n))
   else:raise ValueError(op)
  assert len(result)==base+size and not (data.read() or addresses.read()) and f.tell()==stop
 assert len(result)==len(original)
 return result

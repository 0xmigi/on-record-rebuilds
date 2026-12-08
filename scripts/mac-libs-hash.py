"""Hash every target/deploy/*.so under argv[1]; print 'match <hash>' if one equals
argv[2] (the hash the Linux rebuild matched), else 'differs <hash of the first>'."""
import glob, hashlib, sys

root, expect = sys.argv[1], sys.argv[2]
hashes = []
for so in sorted(glob.glob(f"{root}/**/target/deploy/*.so", recursive=True)):
    h = hashlib.sha256(open(so, "rb").read().rstrip(b"\0")).hexdigest()
    hashes.append(h)
    print(f"# {h} {so}", file=sys.stderr)
if expect in hashes:
    print("match", expect)
elif hashes:
    print("differs", hashes[0])
else:
    print("none -")

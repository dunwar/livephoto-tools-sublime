import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from pairing import check_pair
U=b"123E4567-E89B-12D3-A456-426614174000"
img=b'<rdf:Description apple-fi:ContentIdentifier="'+U+b'"/>'
mov=b"....com.apple.quicktime.content.identifier...."+U
assert check_pair(img,mov)["paired"] is True
assert check_pair(img,b"no id")["paired"] is False
print("ok")

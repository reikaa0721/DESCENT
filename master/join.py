from pathlib import Path
from hashlib import sha256

folder = Path(__file__).resolve().parent
data = b''.join((folder / f'part{i}').read_bytes() for i in range(5))
if sha256(data).hexdigest() != 'db3ca7e9b0f018d42c13f2600c92a54d0bebda7ef39364e1a5656c85cfe5deb8':
    raise ValueError('The five parts do not match the master.')
target = folder.parent / 'DESCENT-master.mp4'
with target.open('xb') as movie:
    movie.write(data)
print(target)

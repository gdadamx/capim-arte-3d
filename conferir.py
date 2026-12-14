"""Confere os insumos do contrato, sem rede ou dependências externas."""
import csv, json, re, struct, shutil, zlib
from pathlib import Path
from collections import Counter

root = Path(__file__).resolve().parent
refs = root / 'referencias'
text = (root / 'CONTRATO.md').read_text(encoding='utf-8-sig')
with (root / '60-props.csv').open(encoding='utf-8-sig', newline='') as f:
    rows = list(csv.reader(f, delimiter=';'))[1:]
assert len(rows) == len(set(r[0] for r in rows)) == 60
assert len(set(r[0].split('_')[0] for r in rows)) == 15
assert Counter(r[1] for r in rows) == {'1':9,'2':26,'3':17,'4':8}
assert {r[0] for r in rows if r[1]=='1'} == set('ARB_A SAM_A GRA_A ALT_A FLO_A TUL_A GIR_A TRO_A PED_A'.split())
table = []
for line in text.splitlines():
    if line.startswith('### Lote '):
        batch = line.split()[2]
    if re.match(r'^\| [A-Z]{3}_[A-Z] \|', line):
        key, *details = [f.strip() for f in line.strip('|').split('|')]
        table.append([key, batch, *details])
assert sorted(table) == sorted(r[:7] for r in rows), 'Divergência entre seção 8 e CSV'
print('60 IDs, 15 famílias, lotes 9 / 26 / 17 / 8. Seção 8 e CSV conferidos.')

def png(data):
    assert data[:8] == b'\x89PNG\r\n\x1a\n'
    offset = 8
    while offset < len(data):
        size = struct.unpack_from('>I',data,offset)[0]
        end = offset + size + 8
        chunk = data[offset+4:end]
        assert zlib.crc32(chunk) == struct.unpack_from('>I',data,end)[0]
        offset = end + 4
        if chunk[:4] == b'IEND':
            return struct.unpack_from('>II',data,16)
    raise ValueError('PNG incompleto')

for name in ('ilha','clareira','pedras','samambaias','Folhas'):
    print(name, png((refs / (name + '.png')).read_bytes()))
for variant, count in zip('ABC', (532,448,588)):
    path = refs / ('Samambaia-' + variant + '.glb')
    data = path.read_bytes()
    magic,version,size,n,kind = struct.unpack_from('<4sIII4s',data)
    assert (magic,version,size,kind) == (b'glTF',2,len(data),b'JSON')
    doc = json.loads(data[20:20+n])
    assert all('uri' not in item for item in doc['buffers']+doc['images'])
    start = 28+n
    assert data[start-4:start] == b'BIN\x00'
    view = doc['bufferViews'][doc['images'][0]['bufferView']]
    pos = start + view.get('byteOffset',0)
    assert png(data[pos:pos+view['byteLength']]) == (128,128)
    prim = doc['meshes'][0]['primitives'][0]
    assert {'POSITION','TEXCOORD_0','COLOR_0'} <= set(prim['attributes'])
    assert doc['accessors'][prim['indices']]['count'] == count*3
    print(path.name, count, 'triângulos, textura embutida')
example = json.loads((root/'catalogo.exemplo.json').read_text(encoding='utf8'))[0]
for key in ('arquivo','textura'):
    assert (root/example[key]).is_file()
print('Blender:', shutil.which('blender') or 'ausente no PATH')
print('Node:', shutil.which('node') or 'ausente no PATH')
print('Insumos conferidos. Inspeção visual e testes de exportação são etapas separadas.')

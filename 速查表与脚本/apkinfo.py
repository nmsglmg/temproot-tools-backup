#!/usr/bin/env python3
"""最小 AXML 解析：从 APK 提取 manifest 关键属性，不依赖外部工具。"""
import os, sys, struct, zipfile, json, hashlib

def u16(b, o): return struct.unpack_from('<H', b, o)[0]
def u32(b, o): return struct.unpack_from('<I', b, o)[0]

def read_strpool(b, off):
    typ, hs, sz = struct.unpack_from('<HHI', b, off)
    assert typ == 1, (typ, off)
    cnt, style_cnt, flags, sstart, styles = struct.unpack_from('<IIIII', b, off + 8)
    utf8 = bool(flags & 0x100)
    arr = off + hs
    out = []
    for i in range(cnt):
        so = u32(b, arr + 4 * i)
        p = off + sstart + so
        if utf8:
            # first byte = utf16 length, second = utf8 byte length
            n = b[p + 1]
            if n & 0x80:
                n = ((n & 0x7f) << 8) | b[p + 2]
                p += 3
            else:
                p += 2
            s = b[p:p + n].decode('utf-8', 'replace')
        else:
            n = u16(b, p)
            if n & 0x8000:
                n = ((n & 0x7fff) << 16) | u16(b, p + 2)
                p += 4
            else:
                p += 2
            s = b[p:p + n * 2].decode('utf-16-le', 'replace')
        out.append(s)
    return out

def attr_value(b, o, strings, resid_map=None, ns=0):
    idx = u32(b, o + 4)
    if ns and resid_map and idx in resid_map:
        name = resid_map[idx]
    elif idx < len(strings):
        name = strings[idx]
    else:
        name = str(idx)
    raw = u32(b, o + 8)
    tsz, res0, dtype, data = struct.unpack_from('<HBBI', b, o + 12)
    if raw != 0xffffffff:
        val = strings[raw] if raw < len(strings) else str(raw)
    elif dtype == 0x03:
        val = strings[data] if data < len(strings) else str(data)
    elif dtype == 0x12:
        val = 'true' if data else 'false'
    elif dtype == 0x10 or dtype == 0x11:
        val = str(data)
    elif dtype == 0x02:
        val = '#%08x' % data
    else:
        val = str(data)
    return name, val

def parse_axml(b):
    strings = []
    resid_map = {}
    attrs = {}
    stack = []
    p = 8 if u16(b, 0) == 0x0003 else 0  # 跳过 RES_XML_TYPE 外层头
    while p + 8 <= len(b):
        typ, hs, sz = struct.unpack_from('<HHI', b, p)
        if sz < 8: break
        if typ == 1 and not strings:
            strings = read_strpool(b, p)
        elif typ == 0x0180:  # RES_XML_RESOURCE_MAP_TYPE
            for i in range((sz - hs) // 4):
                resid_map[u32(b, p + hs + 4 * i)] = strings[i] if i < len(strings) else str(i)
        elif typ == 0x0102:  # start element
            ns = u32(b, p + hs)
            name = strings[u32(b, p + hs + 4)] if u32(b, p + hs + 4) < len(strings) else ''
            ast = u16(b, p + hs + 8)
            asz = u16(b, p + hs + 10)
            acnt = u16(b, p + hs + 12)
            ao = p + hs + ast
            at = {}
            for i in range(acnt):
                k, v = attr_value(b, ao + i * asz, strings, resid_map, u32(b, ao + i * asz))
                at[k] = v
            stack.append((name, at))
            if name == 'manifest':
                attrs.update({k: at[k] for k in ('package', 'versionCode', 'versionName', 'versionCodeMajor') if k in at})
            elif name == 'application':
                attrs.update({'app_label': at.get('label', ''), 'debuggable': at.get('debuggable', ''),
                              'allowBackup': at.get('allowBackup', '')})
        elif typ == 0x0103:
            if stack: stack.pop()
        p += sz
    return attrs, strings

def info(path):
    out = {'file': os.path.basename(path), 'size': os.path.getsize(path)}
    try:
        with zipfile.ZipFile(path) as z:
            names = z.namelist()
            out['zip_entries'] = len(names)
            if 'AndroidManifest.xml' in names:
                mf, _ = parse_axml(z.read('AndroidManifest.xml'))
                out.update(mf)
            profs = [n for n in names if n.startswith('assets/profiles/') and n.endswith('.json')]
            if profs:
                out['profile_count'] = len(profs)
                if 'assets/profiles/index.json' in names:
                    try:
                        idx = json.loads(z.read('assets/profiles/index.json').decode('utf-8'))
                        out['index_keys'] = len(idx)
                        out['index_sample'] = list(idx)[:3]
                    except Exception as e:
                        out['index_err'] = str(e)
            if 'assets/tool' in names:
                out['tool_sha256'] = hashlib.sha256(z.read('assets/tool')).hexdigest()
            for hint in ['classes.dex', 'lib/arm64-v8a/libzstd-jni-1.5.7-6.so']:
                if hint in names: out['has_' + hint.split('/')[-1].split('.')[0]] = True
            out['top'] = [n for n in names if n.count('/') <= 1][:14]
    except Exception as e:
        out['error'] = str(e)
    return out

if __name__ == '__main__':
    for p in sys.argv[1:]:
        print(json.dumps(info(p), ensure_ascii=False))

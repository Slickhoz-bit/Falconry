import sys, zipfile, struct
src, dst = sys.argv[1], sys.argv[2]
zin = zipfile.ZipFile(src)
out = open(dst, 'wb'); central = []
for info in zin.infolist():
    raw = zin.open(info).read()
    if info.compress_type == zipfile.ZIP_STORED:
        data = raw; method = 0
    else:
        import zlib; c = zlib.compressobj(9, zlib.DEFLATED, -15); data = c.compress(raw) + c.flush(); method = 8
    name = info.filename.encode()
    crc = zipfile.crc32(raw) & 0xffffffff
    offset = out.tell()
    extra = b''
    if method == 0:
        hdr_end = offset + 30 + len(name)
        pad = (4 - hdr_end % 4) % 4
        extra = b'\0' * pad
    dt = info.date_time; dosdate = ((dt[0]-1980)<<9)|(dt[1]<<5)|dt[2]; dostime = (dt[3]<<11)|(dt[4]<<5)|(dt[5]//2)
    out.write(struct.pack('<IHHHHHIIIHH', 0x04034b50, 20, 0x0800 if False else 0, method, dostime, dosdate, crc, len(data), len(raw), len(name), len(extra)) + name + extra + data)
    central.append(struct.pack('<IHHHHHHIIIHHHHHII', 0x02014b50, 20, 20, 0, method, dostime, dosdate, crc, len(data), len(raw), len(name), 0, 0, 0, 0, 0, offset) + name)
cd_off = out.tell(); cd = b''.join(central); out.write(cd)
out.write(struct.pack('<IHHHHIIH', 0x06054b50, 0, 0, len(central), len(central), len(cd), cd_off, 0)); out.close()

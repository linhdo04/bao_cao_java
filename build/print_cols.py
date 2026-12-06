import json
d = json.load(open('build/tu_dien_du_lieu.json', encoding='utf-8'))
for t in ['ma_giam_gia', 'san_pham', 'lich_su_trang_thai_don_hang']:
    print('##', t)
    for c in d[t]['cot']:
        print('   %-24s %-32s %s' % (c['ten'], c['kieu'][:32], c['khoa']))

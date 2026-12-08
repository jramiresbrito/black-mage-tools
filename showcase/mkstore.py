# mkstore.py <src.owl>: writes bm-store.owl, a copy with a made-up calendar and one letter, for the store's pictures
import sys, os
s = open(sys.argv[1]).read()
def rep(a, b):
    global s
    assert s.count(a) == 1, a[:60]
    s = s.replace(a, b)
rep('  let calOn = cal != null && cal.granted == true\n  let phoneEv = calOn ? (cal.events ?? []) : []\n',
    '  let calOn = true\n  let phoneEv = now == null ? [] : [{id: "d1", title: "Design review", start: now - 900, end: now + 1800, allDay: false, calendar: "Work", location: ""}, {id: "d2", title: "Lunch with Sam", start: now + 7200, end: now + 10800, allDay: false, calendar: "Home", location: ""}]\n')
rep('  let loading = cal == null || now == null\n', '  let loading = now == null\n')
rep('  let letters = notes != null && notes.available == true ? (notes.items ?? []).filter(i => i.clearable == true) : []\n', '  let letters = [{clearable: true}]\n')
s = '\n'.join(l for l in s.split('\n') if not l.strip().startswith('on mailCount'))
open(os.path.expanduser('~/.config/omalauncher/widgets/bm-store.owl'), 'w').write(s)

import os, shutil, subprocess, sys, time

ROOT = '/tmp/cln7tamper'
SRC = os.path.join(ROOT, 'PaperCLN7')
BK = os.path.join(ROOT, 'PaperCLN7.orig')
env = dict(os.environ)
env['PATH'] = os.path.expanduser('~/.elan/bin') + ':' + env['PATH']


def build():
    t0 = time.time()
    p = subprocess.run(['lake', 'build'], cwd=ROOT, env=env,
                       stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
    return p.returncode == 0, time.time() - t0, p.stdout


def reset():
    if os.path.isdir(SRC):
        shutil.rmtree(SRC)
    shutil.copytree(BK, SRC)


def patch(fname, old, new):
    p = os.path.join(SRC, fname)
    s = open(p).read()
    assert old in s, (fname, old[:40])
    open(p, 'w').write(s.replace(old, new, 1))


if os.path.isdir(BK):
    shutil.rmtree(BK)
shutil.copytree(SRC, BK)

results = []

ok, dt, out = build()
print('baseline: build', 'succeeded' if ok else 'FAILED', '%.0fs' % dt, flush=True)
results.append(('baseline (no defect)', ok, ok))

cases = [
    ('T1 res7 uses x^2 instead of C(x,2)',
     'Basic.lean',
     '(fun m => ((x : ℤ) * ((x : ℤ) - 1) / 2 + (m : ℤ) * ((m : ℤ) - (x : ℤ))) % 8 = 0)',
     '(fun m => ((x : ℤ) * (x : ℤ) + (m : ℤ) * ((m : ℤ) - (x : ℤ))) % 8 = 0)'),
    ('T2 q=7 polynomial coefficient -19208 -> -19209',
     'Moments.lean',
     '= -19208 * c ^ 2',
     '= -19209 * c ^ 2'),
    ('T3 Theorem C quadratic step: drop the nonzero hypothesis',
     'Quadratic.lean',
     '(A B D c1 c2 c3 : ℤ) (hA : A ≠ 0)',
     '(A B D c1 c2 c3 : ℤ) (hA : A ≠ 0 ∨ A = 0)'),
    ('T4 residue step: conclusion weakened to q ∣ (m - m′)',
     'Residue.lean',
     '(h : (q + 1) ∣ q * (m - m\')) : (q + 1) ∣ (m - m\')',
     '(h : (q + 1) ∣ q * (m - m\')) : q ∣ (m - m\')'),
]

for name, fname, old, new in cases:
    reset()
    patch(fname, old, new)
    ok, dt, out = build()
    print(('PASS ' if not ok else 'FAIL ') + name + '  (build ' +
          ('succeeded' if ok else 'failed') + ', %.0fs)' % dt, flush=True)
    results.append((name, not ok, True))
    if ok:
        print(out[-1500:], flush=True)

reset()
ok, dt, out = build()
print('restored: build', 'succeeded' if ok else 'FAILED', flush=True)
results.append(('restored tree builds again', ok, ok))

bad = [r for r in results if not r[1]]
print('\nSUMMARY: %d/%d as expected' % (len(results) - len(bad), len(results)))
for r in results:
    print('  ', 'PASS' if r[1] else 'FAIL', r[0])
sys.exit(1 if bad else 0)

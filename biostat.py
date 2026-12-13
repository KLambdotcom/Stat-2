from math import sqrt, lgamma, exp, erfc

CHI5 = (0, 3.841, 5.991, 7.815, 9.488, 11.07, 12.59, 14.07, 15.51, 16.92, 18.31)

def p():
  input("-- [EXE] suite --")

def r4(x):
  return round(x, 4)

def gl(msg):
  s = input(msg).strip().replace(";", " ").replace(", ", " ")
  out = []
  for t in s.split():
    t = t.rstrip(",.")
    if not t:
      continue
    if t.count(",") > 1 or ("." in t and "," in t):
      for sub in t.split(","):
        if sub:
          out.append(float(sub))
    else:
      out.append(float(t.replace(",", ".")))
  return out

def gmat():
  r = int(input("Nb lignes (blocs): "))
  return [gl("L" + str(i + 1) + ": ") for i in range(r)]

def ranks(v):
  n = len(v)
  idx = sorted(range(n), key=lambda i: v[i])
  rk = [0.0] * n
  ties = []
  i = 0
  while i < n:
    j = i + 1
    while j < n and v[idx[j]] == v[idx[i]]:
      j += 1
    rm = (i + 1 + j) / 2.0
    for k in range(i, j):
      rk[idx[k]] = rm
    if j - i > 1:
      ties.append((v[idx[i]], j - i))
    i = j
  T = sum(u ** 3 - u for _, u in ties)
  return rk, ties, T

def bincdf(k, n):
  s = 0.0
  for i in range(int(k) + 1):
    c = exp(lgamma(n + 1) - lgamma(i + 1) - lgamma(n - i + 1))
    s += c * (0.5 ** n)
  return s

def pnorm(z):
  pb = erfc(abs(z) / sqrt(2.0))
  print("p_uni=", r4(pb / 2), "p_bil=", r4(pb))

def tchi(ddl, stat="stat"):
  print("TABLE: Chi2 a ddl=", ddl)
  if 1 <= ddl < len(CHI5):
    print("Seuil 5% =", CHI5[ddl])
  print("Rejet H0 si", stat, "> seuil")

# 1. WILCOXON / MANN-WHITNEY (2 indep)
def wmw(A, B):
  nA, nB = len(A), len(B)
  N = nA + nB
  rk, ties, T = ranks(A + B)
  rA, rB = rk[:nA], rk[nA:]
  SRA, SRB = sum(rA), sum(rB)
  print("=== WILCOXON / MANN-W ===")
  print("nA=", nA, "nB=", nB, "N=", N)
  print("Rangs A:", rA)
  print("Rangs B:", rB)
  print("Ex-aequo(val,u):", ties)
  print("Sum(u^3-u)=", T)
  p()
  print("SR_A=", SRA, "SR_B=", SRB)
  print("Verif N(N+1)/2=", N * (N + 1) / 2)
  m, n = (nA, nB) if nA <= nB else (nB, nA)
  srm = SRA if nA <= nB else SRB
  if nA <= 10 and nB <= 10:
    print("TABLE: Wilcoxon (n<=10)")
    print("Lire: m=%d, n=%d (m+%d)" % (m, n, n - m))
    print("SR(petit lot)=", srm)
    print("Rejet H0 si hors [s1,s2]")
  p()
  print("--- Mann-Whitney ---")
  print("U = R - n(n+1)/2")
  UA = SRA - nA * (nA + 1) / 2.0
  UB = nA * nB - UA
  print("UA=", UA, "UB=", UB)
  print("Umin=", min(UA, UB))
  if n <= 20:
    print("TABLE: Mann-Whitney(n<=20)")
    print("Lire: n1=%d, n2=%d (n2-n1=%d)" % (m, n, n - m))
    print("Rejet H0 si Umin <= Useuil")
  p()
  print("--- Approx Normale (n>=10) ---")
  E = nA * (N + 1) / 2.0
  V = nA * (N + 1) * (N - nA) / 12.0
  print("E=M(N+1)/2 =", r4(E))
  print("V=M(N+1)(N-M)/12 =", r4(V))
  if T > 0:
    corr = (nA * (N - nA) / (12.0 * N * (N - 1))) * T
    Vc = V - corr
    print("Corr=", r4(corr), "V'=", r4(Vc))
  else:
    Vc = V
  z = (SRA - E) / sqrt(Vc)
  print("SR*=(SR_A-E)/sqrt(V')=", r4(z))
  print("TABLE: Normale N(0,1)")
  print("Seuil 5%: bil=1.96 uni=1.645")
  print("Rejet H0 si |SR*| > seuil")
  pnorm(z)

# 2. APPARIES : SIGNES + WILCOXON RANGS SIGNES
def app(A, B):
  d = [round(a - b, 6) for a, b in zip(A, B)]
  dnz = [x for x in d if x != 0]
  n = len(dnz)
  if n == 0:
    print("Toutes diff = 0!")
    return
  np_ = sum(1 for x in dnz if x > 0)
  nm_ = n - np_
  print("=== 2 ECH. APPARIES ===")
  print("d=A-B:", d)
  print("Sans 0: n'=", n, "+:", np_, "-:", nm_)
  p()
  print("--- Test des Signes ---")
  k = min(np_, nm_)
  pu = bincdf(k, n)
  print("Loi B(n', 0.5), a=min(+,-)=", k)
  print("TABLE: Signes / B(n',0.5)")
  print("Lire: n=%d, a=%d -> P(X<=a)" % (n, k))
  print("p_uni=", r4(pu), "p_bil=", r4(min(1.0, 2 * pu)))
  print("Rejet H0 si p <= 0.05")
  p()
  print("--- Wilcoxon Rangs Signes ---")
  ad = [abs(x) for x in dnz]
  rk, ties, T = ranks(ad)
  print("|d|:", ad)
  print("Rangs:", rk)
  print("Ex-aequo:", ties)
  Vp = sum(r for x, r in zip(dnz, rk) if x > 0)
  Vm = sum(r for x, r in zip(dnz, rk) if x < 0)
  vm = min(Vp, Vm)
  print("Vs+=", Vp, "Vs-=", Vm)
  print("Verif n'(n'+1)/2=", n * (n + 1) / 2)
  if n < 20:
    print("TABLE: Wilcox rangs signes")
    print("Lire: n=%d, a=%g" % (n, vm))
    print("Rejet H0 si Vmin <= Vseuil")
  else:
    E = n * (n + 1) / 4.0
    V = n * (n + 1) * (2 * n + 1) / 24.0 - T / 48.0
    z = (vm - E) / sqrt(V)
    print("Approx Normale (n'>=20):")
    print("E=", r4(E), "V=", r4(V))
    print("z=(Vmin-E)/sqrt(V)=", r4(z))
    print("TABLE: Normale N(0,1)")
    print("Rejet H0 si |z|>1.96(b)/1.645(u)")
    pnorm(z)

# 3. KRUSKAL-WALLIS (k > 2 indep)
def kw(G):
  k = len(G)
  ns = [len(g) for g in G]
  allv = []
  for g in G:
    allv += g
  N = len(allv)
  rk, ties, T = ranks(allv)
  print("=== KRUSKAL-WALLIS ===")
  print("k=", k, "N=", N, "ni=", ns)
  print("Ex-aequo:", ties)
  print("T=Sum(u^3-u)=", T)
  p()
  pos = 0
  S = 0.0
  for i in range(k):
    ni = ns[i]
    Ri = sum(rk[pos:pos + ni])
    pos += ni
    q = (Ri * Ri) / ni
    S += q
    print("G%d n=%d R=%g R2/n=%g" % (i + 1, ni, Ri, r4(q)))
  print("Sum(R2/n)=", r4(S))
  p()
  print("H=[12/(N(N+1))]*Sum-3(N+1)")
  H = (12.0 / (N * (N + 1))) * S - 3.0 * (N + 1)
  print("H =", r4(H))
  if T > 0:
    den = 1.0 - T / (N * (N * N - 1.0))
    Hp = H / den
    print("Corr=1-T/(N(N2-1))=", r4(den))
    print("H'=H/Corr =", r4(Hp))
  if (k == 3 and min(ns) > 5) or (k > 3 and min(ns) >= 4):
    tchi(k - 1, "H(ou H')")
  else:
    print("TABLE: Kruskal-Wallis exacte")
    print("Lire: k=%d, ni=%s" % (k, str(ns)))
    print("Rejet H0 si H >= Hseuil")
    print("(Sinon approx Chi2 ddl=%d)" % (k - 1))

# 4. FRIEDMAN (2 fact sans rep)
def fried(M):
  b = len(M)
  k = len(M[0])
  R = [0.0] * k
  T = 0
  print("=== FRIEDMAN ===")
  print("b(blocs)=", b, "k(trait)=", k)
  for i in range(b):
    rk, ties, ti = ranks(M[i])
    T += ti
    print("B%d rg: %s" % (i + 1, str(rk)))
    for j in range(k):
      R[j] += rk[j]
  p()
  print("Sommes Rj:", R)
  SR2 = sum(x * x for x in R)
  print("Sum(Rj^2)=", r4(SR2), "T=", T)
  print("Q=[12/(bk(k+1))]*SR2-3b(k+1)")
  Q = (12.0 / (b * k * (k + 1))) * SR2 - 3.0 * b * (k + 1)
  print("Q =", r4(Q))
  if T > 0:
    den = 1.0 - T / (b * k * (k * k - 1.0))
    Qp = Q / den
    print("Corr=1-T/(bk(k2-1))=", r4(den))
    print("Q'=Q/Corr =", r4(Qp))
  if (k == 3 and b <= 9) or (k == 4 and b <= 4):
    print("TABLE: Friedman exacte")
    print("Lire: l=k=%d, m=b=%d" % (k, b))
    print("Rejet H0 si Q(ou Q') >= Qseuil")
  tchi(k - 1, "Q(ou Q')")

# 5. SPEARMAN (Correlation de rang)
def spear(X, Y):
  n = len(X)
  rx, tx, Tx = ranks(X)
  ry, ty, Ty = ranks(Y)
  d = [a - b for a, b in zip(rx, ry)]
  sd2 = sum(x * x for x in d)
  D = n * (n * n - 1.0)
  print("=== SPEARMAN ===")
  print("n=", n, "n(n^2-1)=", D)
  print("r(X):", rx)
  print("r(Y):", ry)
  print("d=rX-rY:", d)
  p()
  print("Sum(d^2)=", r4(sd2))
  print("rho=1-6*Sum(d2)/(n(n2-1))")
  rho = 1.0 - (6.0 * sd2) / D
  print("rho =", r4(rho))
  rc = rho
  if Tx > 0 or Ty > 0:
    up, vp = Tx / 12.0, Ty / 12.0
    print("Ex-aequo: u'=", r4(up), "v'=", r4(vp))
    num = D - 6.0 * sd2 - 6.0 * (up + vp)
    den = sqrt((D - 12.0 * up) * (D - 12.0 * vp))
    rc = num / den
    print("rho_corr =", r4(rc))
  if n <= 30:
    print("TABLE: Spearman (n<=30)")
    print("Lire: n=%d (uni ou bilat)" % n)
    print("Rejet H0 si |rho| >= seuil")
  else:
    z = rc * sqrt(n - 1.0)
    print("Approx Normale (n>30):")
    print("z=rho*sqrt(n-1)=", r4(z))
    print("TABLE: Normale N(0,1)")
    print("Rejet H0 si |z|>1.96(b)/1.645(u)")
    pnorm(z)

# 6. CHI-2 D'INDEPENDANCE
def chi2(M):
  r, c = len(M), len(M[0])
  ri = [sum(row) for row in M]
  cj = [sum(M[i][j] for i in range(r)) for j in range(c)]
  N = sum(ri)
  print("=== CHI-2 INDEP ===")
  print("Marges L:", ri)
  print("Marges C:", cj, "N=", N)
  print("n'ij = (ni. * n.j) / N")
  p()
  obs2 = 0.0
  yat = 0.0
  low = 0
  for i in range(r):
    for j in range(c):
      e = ri[i] * cj[j] / float(N)
      if e < 5:
        low += 1
      ct = ((M[i][j] - e) ** 2) / e
      obs2 += ct
      if r == 2 and c == 2:
        yat += ((abs(M[i][j] - e) - 0.5) ** 2) / e
      print("(%d,%d) o=%g e=%g c=%g" % (i + 1, j + 1, M[i][j], r4(e), r4(ct)))
    p()
  if low > 0:
    print("ALERTE:", low, "cases n'<5!")
    if r == 2 and c == 2:
      print("-> Yates (3<n'<5) ou Fisher")
    else:
      print("-> Regrouper des classes!")
  print("Chi2 = Sum((o-e)^2/e)=", r4(obs2))
  if r == 2 and c == 2:
    print("Yates (2x2) =", r4(yat))
  tchi((r - 1) * (c - 1), "Chi2")

# 7. FISHER EXACT (2x2)
def hprob(a, r1, r2, c1, N):
  b = r1 - a
  c = c1 - a
  d = r2 - c
  num = lgamma(r1 + 1) + lgamma(r2 + 1) + lgamma(c1 + 1) + lgamma(N - c1 + 1)
  den = lgamma(a + 1) + lgamma(b + 1) + lgamma(c + 1) + lgamma(d + 1) + lgamma(N + 1)
  return exp(num - den)

def fisher(a, b, c, d):
  a, b, c, d = int(a), int(b), int(c), int(d)
  r1, r2 = a + b, c + d
  c1, c2 = a + c, b + d
  N = r1 + r2
  print("=== FISHER EXACT ===")
  print("L1:%d %d (%d) L2:%d %d (%d)" % (a, b, r1, c, d, r2))
  print("C1=%d C2=%d N=%d" % (c1, c2, N))
  print("P=(r1!r2!c1!c2!)/(a!b!c!d!N!)")
  xmin = max(0, r1 - c2)
  xmax = min(r1, c1)
  pobs = hprob(a, r1, r2, c1, N)
  print("P_obs(a=%d) = %.5f" % (a, pobs))
  p()
  pinf, psup, pbil = 0.0, 0.0, 0.0
  for x in range(xmin, xmax + 1):
    px = hprob(x, r1, r2, c1, N)
    if x <= a:
      pinf += px
    if x >= a:
      psup += px
    if px <= pobs + 1e-12:
      pbil += px
    if px <= pobs + 1e-9 or x == a:
      print("a=%d: P=%.5f" % (x, px))
  p()
  print("p_uni (a<=%d) = %.5f" % (a, pinf))
  print("p_uni (a>=%d) = %.5f" % (a, psup))
  print("p_bil (P<=Pobs)= %.5f" % min(1.0, pbil))
  print("TABLE: Aucune (p exacte)")
  print("Rejet H0 si p <= 0.05")

# 8. TEST DE LA MEDIANE (MOOD)
def med(A, B):
  s = sorted(A + B)
  N = len(s)
  m = s[N // 2] if N % 2 == 1 else (s[N // 2 - 1] + s[N // 2]) / 2.0
  a = sum(1 for x in A if x < m)
  b = sum(1 for x in B if x < m)
  c = len(A) - a
  d = len(B) - b
  print("=== TEST MEDIANE ===")
  print("N=", N, "Mediane=", m)
  print("<med : A=", a, "B=", b)
  print(">=med: A=", c, "B=", d)
  p()
  fisher(a, b, c, d)

# 9. MCNEMAR (2x2 apparie)
def mcnemar(b, c):
  print("=== MCNEMAR ===")
  print("Discordants: b=", b, "c=", c)
  s = int(b + c)
  if s == 0:
    print("b+c=0, aucune discordance!")
    return
  print("e=(b+c)/2 =", s / 2.0)
  if s <= 10:
    k = int(min(b, c))
    pu = bincdf(k, s)
    print("ALERTE: b+c<=10!")
    print("TABLE: Binomiale B(%d, 0.5)" % s)
    print("Lire: n=%d, a=%d" % (s, k))
    print("p_uni=", r4(pu), "p_bil=", r4(min(1.0, 2 * pu)))
    print("Rejet H0 si p <= 0.05")
  else:
    q = ((b - c) ** 2) / float(s)
    qc = ((max(0.0, abs(b - c) - 1.0)) ** 2) / float(s)
    print("Chi2=(b-c)^2/(b+c) =", r4(q))
    print("Corr Yates =", r4(qc))
    tchi(1, "Chi2")

# LANCEUR DE TEST
def run(ch):
  if ch == "1":
    wmw(gl("Lot A: "), gl("Lot B: "))
  elif ch == "2":
    app(gl("Serie 1: "), gl("Serie 2: "))
  elif ch == "3":
    k = int(input("Nb groupes k: "))
    kw([gl("G" + str(i + 1) + ": ") for i in range(k)])
  elif ch == "4":
    M = gmat()
    fried(M)
    if input("Transposer(o/n)?") == "o":
      Mt = [[M[i][j] for i in range(len(M))] for j in range(len(M[0]))]
      fried(Mt)
  elif ch == "5":
    spear(gl("X: "), gl("Y: "))
  elif ch == "6":
    chi2(gmat())
  elif ch == "7":
    v = gl("a b c d: ")
    fisher(v[0], v[1], v[2], v[3])
  elif ch == "8":
    med(gl("Lot A: "), gl("Lot B: "))
  elif ch == "9":
    v = gl("b c (discordants): ")
    mcnemar(v[0], v[1])

# 0. ARBRE DECISIONNEL
def arbre():
  print("=== ARBRE DECISIONNEL ===")
  print("1:Comparer groupes(Quanti)")
  print("2:Lien 2 var(Quanti/Ord)")
  print("3:Var Qualitative(Effectifs)")
  q1 = input("Objectif (1-3): ")
  if q1 == "2":
    print("-> CORRELATION SPEARMAN")
    run("5")
  elif q1 == "3":
    q2 = input("1:Indep  2:Apparie(2x2)? ")
    if q2 == "2":
      print("-> TEST DE MCNEMAR")
      run("9")
    else:
      q3 = input("1:Tab 2x2(n'<5) 2:Chi2? ")
      if q3 == "1":
        print("-> TEST EXACT DE FISHER")
        run("7")
      else:
        print("-> CHI-2 D'INDEPENDANCE")
        run("6")
  elif q1 == "1":
    q2 = input("Nb facteurs? 1:Un 2:Deux ")
    if q2 == "2":
      q3 = input("Rep/case? 1:Non(1) 2:Oui ")
      if q3 == "1":
        print("-> TEST DE FRIEDMAN")
        run("4")
      else:
        print("-> SCHEIRER-RAY-HARE")
        print("(R: pkg rcompanion,")
        print("pas de calcul a la main)")
    else:
      q3 = input("Nb groupes? 1:Deux 2:>2 ")
      q4 = input("1:Indep  2:Apparies? ")
      if q3 == "1" and q4 == "1":
        print("-> WILCOXON / MANN-WHITNEY")
        print("(ou Mediane, moins puissant)")
        if input("1:Wilcox/MW 2:Mediane? ") == "2":
          run("8")
        else:
          run("1")
      elif q3 == "1" and q4 == "2":
        print("-> WILCOXON RANGS SIGNES")
        print("(+ Test des Signes)")
        run("2")
      elif q3 == "2" and q4 == "1":
        print("-> KRUSKAL-WALLIS")
        print("(Post-hoc: Dunn / Nemenyi)")
        run("3")
      else:
        print("-> TEST DE FRIEDMAN")
        print("(blocs=indiv, trait=cond)")
        run("4")

# MENU PRINCIPAL
def menu():
  while True:
    print("\n0:ARBRE DECISIONNEL (Aide)")
    print("1:Wilcox/MW  2:Apparies")
    print("3:Kruskal    4:Friedman")
    print("5:Spearman   6:Chi2")
    print("7:Fisher     8:Mediane")
    print("9:McNemar    q:Quitter")
    ch = input("Choix (0-9, q): ")
    if ch == "" or ch == "q" or ch == "Q":
      break
    try:
      if ch == "0":
        arbre()
      elif ch in "123456789":
        run(ch)
    except Exception as e:
      print("Erreur saisie:", e)
    p()

menu()

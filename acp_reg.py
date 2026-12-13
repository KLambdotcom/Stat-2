def r4(x):
  return round(x, 4)

def gl(msg):
  s = input(msg).strip().replace(";", " ").replace(", ", " ")
  return [float(x.replace(",", ".")) for x in s.split() if x]

def acp():
  ev = gl("Val propres ($eig): ")
  tot = sum(ev)
  print("Somme (p) =", r4(tot))
  cum = 0.0
  for i, v in enumerate(ev):
    pc = (v / tot) * 100.0
    cum += pc
    print("Axe%d: %.2f%% (cum %.2f%%)" % (i + 1, pc, cum))

def reg():
  print("1:Tableau complet(SSreg,SSres)")
  print("2:Tableau tronque(SSreg,F,ddl)")
  m = input("Mode (1/2): ")
  if m == "1":
    ssr = float(input("SS_reg (ou SS_fact): ").replace(",", "."))
    sse = float(input("SS_res: ").replace(",", "."))
    dfr = int(input("df_reg (1 si reg): "))
    dfe = int(input("df_res (n-2 ou N-k): "))
    msr = ssr / dfr
    mse = sse / dfe
    F = msr / mse
    sst = ssr + sse
    print("MS_reg =", r4(msr))
    print("MS_res =", r4(mse))
    print("F = MSr/MSe =", r4(F))
    print("SS_tot =", r4(sst))
    print("R2 = SSr/SSt =", r4(ssr / sst))
  elif m == "2":
    ssr = float(input("SS_reg: ").replace(",", "."))
    F = float(input("F value: ").replace(",", "."))
    dfr = int(input("df_reg (1 si reg): "))
    dfe = int(input("df_res (n-2): "))
    msr = ssr / dfr
    mse = msr / F
    sse = mse * dfe
    sst = ssr + sse
    print("MS_res = MSr/F =", r4(mse))
    print("SS_res = MS_res*df =", r4(sse))
    print("SS_tot =", r4(sst))
    print("R2 = SSr/SSt =", r4(ssr / sst))

def menu_b():
  while True:
    print("\n=== PARTIE B ===")
    print("1:ACP (% inertie)")
    print("2:Reg / ANOVA (R2, ?)")
    print("0:Quitter")
    c = input("Choix: ")
    if c == "" or c == "0":
      break
    try:
      if c == "1":
        acp()
      elif c == "2":
        reg()
    except Exception as e:
      print("Erreur:", e)
    input("-- [EXE] suite --")

menu_b()

tokendef p():
  input("-- [EXE] --")

def show(pages):
  for i, pg in enumerate(pages):
    print("\n[%d/%d]" % (i + 1, len(pages)))
    for l in pg:
      print(l)
    p()

def f_arbre():
  show([
    [
      "=== 1. ARBRE: BASE ===",
      "UNITE (cm,g,%,RLU,mmol):",
      " -> Wilcox/Krusk/Fried/Spear",
      "COMPTAGE (nb d'individus):",
      " -> Chi2 / Fisher / McNemar",
      "",
      "2 mesures DIFF (X et Y):",
      " -> SPEARMAN (pas apparie!)"
    ],
    [
      "=== 2. COMPARER GROUPES ===",
      "2 indep: WILCOX/MANN-WHITNEY",
      " (Mediane = moins puissant)",
      "2 app (mesure): WILCOX RANGS",
      " SIGNES (> Test des signes)",
      ">2 indep (1 fact): KRUSKAL",
      " Post-hoc: DUNN ou NEMENYI",
      " JAMAIS Tukey/pairwise.t !"
    ],
    [
      "=== 3. DEUX FACTEURS ===",
      "Compter valeurs PAR CASE:",
      "1 val/case -> FRIEDMAN",
      " (Faire 2x: col + lignes!)",
      ">=2 rep/case ->",
      " SCHEIRER-RAY-HARE (R seul)",
      "",
      "40 souris en 4 lots = KRUSKAL"
    ],
    [
      "=== 4. EFFECTIFS (QUALI) ===",
      "Memes indiv 2x (oui/non):",
      " -> MCNEMAR (2x2 apparie)",
      "Lots indep 2x2 et n'<5:",
      " -> FISHER EXACT",
      "Lots indep et tous n'>=5:",
      " -> CHI-2 INDEPENDANCE",
      "(si >2x2 et n'<5: regrouper)"
    ]
  ])

def f_redac():
  show([
    [
      "=== REDACTION COPIE (5 PTS) ===",
      "1.Plan: var, nb fact, indep/",
      "  apparie, nb rep, N",
      "2.Choix test + raison non-p",
      "  (+ puissance si 2 choix)",
      "3.H0, H1 (uni/bilat), a=5%",
      "4.Formule, rangs/T, stat",
      "5.Concl. bio en 1 phrase"
    ],
    [
      "=== UNI vs BILATERAL ===",
      "Bilat: differe, varie, lie",
      "Unilat: augmente, diminue,",
      " plus toxique, stabilise",
      "(Verif que le sens observe",
      " va bien dans le sens H1!)",
      "Attention: respecter limites",
      " (2 phrases / 4 lignes max)"
    ],
    [
      "=== SENS DE REJET DE H0 ===",
      "REJET si PETIT (<= seuil):",
      " Mann-Whitney (Umin)",
      " Wilcox rangs signes (Vmin)",
      " Toute p-value (p <= 0.05)",
      "REJET si HORS [s1, s2]:",
      " Wilcox SR (n <= 10)"
    ],
    [
      "=== SENS DE REJET (SUITE) ===",
      "REJET si GRAND (>= ou >):",
      " Normale |z| (>1.96b/1.645u)",
      " Chi-2 (> seuil ddl)",
      " Kruskal-Wallis (H ou H')",
      " Friedman (Q ou Q')",
      " Spearman (|rho| >= seuil)"
    ]
  ])

def f_r():
  show([
    [
      "=== SORTIES R & DDL ===",
      "wilcox.test: W=U(ind), V=Vs+",
      "kruskal.test: df = k - 1",
      "friedman.test: df = k - 1",
      "chisq.test: df = (L-1)(C-1)",
      " Warning => au moins 1 n'<5",
      "mcnemar.test: df = 1",
      "anova: dfF=k-1, dfRes=N-k"
    ],
    [
      "=== CRITIQUE STAGIAIRE R ===",
      "1.factor() oublie sur var",
      "  codee en chiffres (1,2,3)",
      "2.Pipeline incoherent:",
      "  kruskal + pairwise.t/Tukey",
      "  -> FAUTE! (Dunn/Nemenyi)",
      "3.2e facteur/interac ignore",
      "4.Non-param si param OK"
    ],
    [
      "=== BLOCS R CLASSIQUES ===",
      "read.table/head: import/vue",
      "factor(): declare facteur",
      "residuals()+shapiro.test():",
      " normalite des residus",
      "bartlett.test(): homosced.",
      "anova()/kruskal(): test glob",
      "TukeyHSD/Dunn: post-hoc"
    ]
  ])

def f_acp():
  show([
    [
      "=== DEFINITIONS ACP (DM) ===",
      "But: reduire dim (p var ->",
      " axes orthogonaux non corr.)",
      " en gardant max variance.",
      "Centrer: x - moy (moy=0)",
      "Reduire: / s (var=1, unites)",
      "Val propre: % variance axe",
      "Info cachee ? FAUX !"
    ],
    [
      "=== LIRE ACP (ade4) ===",
      "dudi.pca(): lance ACP",
      "$eig: val propres (sum = p)",
      " % axe i = (eig_i / p)*100",
      "$co + s.arrow: VARIABLES",
      "$li + s.label: INDIVIDUS",
      "Var supp (ex: IMC, sexe):",
      " HORS calcul, aide lecture"
    ],
    [
      "=== FLECHES & INDIVIDUS ===",
      "Longue (pres bord): bien rep",
      "0 deg: corr + | 180: corr -",
      "90 deg: indep (non corr.)",
      "1.Donner % Axe1, Axe2, cum",
      "2.Nommer Axe1 puis Axe2",
      "3.Superposer indiv/fleches",
      "  (cote fleche = val haute)"
    ],
    [
      "=== K-MEANS (CENTRES MOB.) ===",
      "Pourquoi 'centres mobiles'?",
      " Barycentres bougent a",
      " chaque iteration.",
      "Phases: 1.Init k centres",
      " 2.Assignation (plus proche,",
      "   tracer mediatrice)",
      " 3.Maj barycentres (repeter)"
    ]
  ])

def f_reg():
  show([
    [
      "=== REG LIN APRES ACP ===",
      "Garder var alignees avec Y",
      "Ecarter var a 90 deg (indep)",
      "R2 = SS_reg / SS_tot",
      "SS_tot = SS_reg + SS_res",
      "Tableau tronque (meme Y):",
      " SS_tot IDENTIQUE !",
      " ou MSres=MSr/F, SSres=MS*df"
    ],
    [
      "=== 4 CONDITIONS REG LIN ===",
      "1.Independance observations",
      "2.Linearite relation X - Y",
      "3.Normalite des residus",
      "  (shapiro.test: H0=normal,",
      "   p > 0.05 => validee!)",
      "4.Homoscedasticite residus",
      "  (variance constante)"
    ],
    [
      "=== ECHELLE P-VALUE (DM) ===",
      "p < 0.001: preuve tres forte",
      "  contre H0 (pour H1)",
      "0.01 < p < 0.05: signi. a",
      "  5% mais pas a 1%",
      "0.05 < p < 0.10: signi. a",
      "  10% seulement",
      "p > 0.10: pas de preuve"
    ]
  ])

def menu_m():
  while True:
    print("\n=== MEMO BIOSTATS ===")
    print("1:Arbre & Pieges")
    print("2:Redaction & Rejet H0")
    print("3:Sorties R & Critiques")
    print("4:ACP & K-means (DM)")
    print("5:Reg Lin & p-values")
    print("0:Quitter")
    c = input("Choix: ")
    if c == "" or c == "0":
      break
    if c == "1":
      f_arbre()
    elif c == "2":
      f_redac()
    elif c == "3":
      f_r()
    elif c == "4":
      f_acp()
    elif c == "5":
      f_reg()

menu_m()

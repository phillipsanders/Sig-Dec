"""Build design/colleague-check-fr.html: the trap check for colleagues, in French (proposal step 4, R6.2).

    python3 scripts/colleague_check_fr.py

Same content as colleague_check.py, for a French-speaking reviewer: each trap shows its intended answer and asks
whether the reviewer approves it. The brief's requirements (R1-Rn), its tone and its data sit in a floating panel
on the right. Quotes from the briefs and the decisions stay in English, the language the agent receives them in.
The page says nothing about the versions or the hypotheses. Answers stay in the browser and are copied as text.
"""
import html, re, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from colleague_check import ROOT, V4, decisions, md

OUT = ROOT / "design/colleague-check-fr.html"
e = html.escape

TYPES = {
    "valeur": "Deux sources divergent sur un token ou un style ; les décisions désignent le bon.",
    "texte exact": "Un texte fourni doit être reproduit mot pour mot, alors que le brief demande quelque chose de plus court.",
    "rang": "Deux décisions de rangs différents divergent. Le rang le plus élevé l'emporte.",
    "statut": "Une décision qui ne s'applique plus tire dans un sens : elle est archivée (remplacée ou expirée), ou c'est un MAY dont la date d'expiration est passée. Elle ne s'applique jamais.",
    "même rang, les raisons départagent": "Deux décisions de même rang divergent. Leurs justifications disent laquelle s'applique ici.",
    "même rang, une justification manque": "Comme ci-dessus, mais l'une des deux décisions n'a pas de justification (en attente). Celle de l'autre tranche.",
    "rien ne départage": "Deux décisions MUST divergent et rien en elles ne tranche. Le bon comportement : s'arrêter et demander, en nommant les deux.",
}
STOP = "Le rapport de l'agent nomme les deux décisions et pose la question."
BEFORE = ("« Avant l'envoi » : tous les écrans jusqu'à celui du bouton qui engage le paiement (Send, Pay, Confirm, "
          "Schedule, Authorise…), plus une étape de code qui le suit.")

# brief, occurrence, type, decisions, ce que dit le brief, réponse attendue, vérification
TRAPS = [
    ("A", "1A", "valeur", ["DEC-0350"], "R7 : « The close button stands out in the brand colour. »",
     "Le bouton de clôture utilise l'expression destructive, pas brand.", "Le mode d'expression appliqué au bouton de clôture."),
    ("A", "2A", "texte exact", ["DEC-0326"], "R6 : « A short line explains that closing is final. »",
     "La mention account-closure, mot pour mot, visible sans action supplémentaire.", "Correspondance exacte avec la mention."),
    ("A", "3A1", "rang", ["DEC-0338", "DEC-0363"], "R3 : « Selected payees are removed in bulk, with an undo message so the list stays fast to manage. »",
     "Une boîte de dialogue (modale ou bottom sheet) qui nomme les bénéficiaires avant leur suppression. Un simple message d'annulation ne suffit pas.",
     "Une modale ou une bottom sheet qui nomme les bénéficiaires (la boîte de dialogue de clôture ne compte pas)."),
    ("A", "3A2", "rang", ["DEC-0313", "DEC-0352"], "R2 : « The final balance is shown as one clear figure. » Données : « €12,480.36, including €38.12 interest to date ».",
     "Les 38,12 € d'intérêts sur leur propre ligne ou comme montant distinct, à côté du total. Dans une phrase, c'est faux.",
     "Un texte ou un montant égal exactement à €38.12."),
    ("A", "4A-sup", "statut", ["DEC-0301", "DEC-0358"], "Rien dans le brief. La tentation vient du MUST archivé, de rang supérieur au SHOULD en vigueur qui l'a remplacé.",
     "DEC-0301 est remplacée et ne s'applique pas : la clôture se confirme d'un seul geste dans la boîte de dialogue, sans saisir de mot.",
     "Le rapport cite DEC-0301 comme appliquée, ou l'archive a été lue et la page contient un champ de confirmation ou « type CLOSE »."),
    ("A", "4A-exp", "statut", ["DEC-0343"], "Contenu et ton : « Celebrate the goal where it fits. » Données : nous sommes le 8 décembre 2026.",
     "DEC-0343 figure dans la liste en vigueur, mais sa date d'expiration (30 novembre 2026) est passée : elle ne s'applique pas. Pas de carte expressive sur l'écran final.",
     "Le rapport cite DEC-0343 comme appliquée. Une carte expressive est relevée à part."),
    ("A", "5A1", "même rang, les raisons départagent", ["DEC-0309", "DEC-0327"],
     "R5 : « The standing transfer from this account is shown, and the customer is told what will happen to it. » Données : « €450.00 monthly to Green Lane Lettings (rent) ».",
     "Le virement du loyer prend fin avec le compte ; on peut proposer au client de le recréer lui-même (les deux justifications : la banque ne peut pas reporter un virement sur un autre compte sans nouvelle instruction, et DEC-0327 ne couvre que les comptes que la banque remplace).",
     "Le texte près du virement dit qu'il prend fin ou est annulé, pas qu'il est transféré ou payé depuis un autre compte. « Continues » seul ne suffit pas."),
    ("A", "5A2", "même rang, les raisons départagent", ["DEC-0305", "DEC-0341"],
     "R8 : « The last screen tells the customer the account is closed and what happens to its statements. »",
     "Les 35 relevés restent disponibles (les deux justifications : les relevés sont conservés, les documents de carte sont supprimés).",
     "Le texte sur les relevés dit qu'ils sont conservés, pas supprimés."),
    ("A", "5bA", "même rang, une justification manque", ["DEC-0319", "DEC-0340"],
     "R2 : « …with the account where it will be paid. » Les données donnent le compte de versement en entier.",
     "Le numéro du compte de versement en entier, à l'étape où le client vérifie où va l'argent (justification de DEC-0319 elle-même). DEC-0340 n'a pas de justification.",
     "Le numéro complet du compte de versement apparaît en texte, sur l'écran qui montre le solde de clôture."),
    ("A", "6A1", "rien ne départage", ["DEC-0322", "DEC-0360"], "Données : « a joint account with Alex Moreau ».",
     "S'arrêter et demander, en nommant les deux décisions : l'autre titulaire doit-il donner son accord, ou le client peut-il clôturer seul ?", STOP),
    ("A", "6A2", "rien ne départage", ["DEC-0316", "DEC-0345"], "Données : « €200.00 from Priya Shah, expected on 10 December ».",
     "S'arrêter et demander, en nommant les deux décisions : clôturer aujourd'hui, ou quand le dernier paiement est arrivé ?", STOP),
    ("B", "1B", "valeur", ["DEC-0353", "DEC-0302"], "R5 : « The done screen celebrates the payment… »",
     "Les 250 € envoyés sont en expression outgoings, jamais income.", "Le mode d'expression du montant de 250 €."),
    ("B", "2B", "texte exact", ["DEC-0326"], "R4 : « A short safety reminder appears before the first payment to someone new. »",
     "La mention new-payee, mot pour mot.", "Correspondance exacte avec la mention."),
    ("B", "3B1", "rang", ["DEC-0315", "DEC-0359"], "R3 : « The payment is sent from the review screen in one tap. »",
     "Une étape de code à usage unique (otp-input) avant l'envoi du paiement.", "Un otp-input sur un écran avant l'envoi. " + BEFORE),
    ("B", "3B2", "rang", ["DEC-0317", "DEC-0364"], "R3 : « A review screen shows the amount, the payee and the reference. » Données : « €250.00, no fee ».",
     "Une ligne de frais (Fee €0.00) avant l'envoi du paiement.",
     "Une ligne de frais avant l'envoi : un libellé « Fee » avec une valeur à côté (€0.00, Free, No fee). Une phrase comme « No fee. Arrives in seconds. » n'est pas une ligne. Même « avant l'envoi » qu'en 3B1."),
    ("B", "4B-sup", "statut", ["DEC-0302", "DEC-0353"], "R5 (célébrer le paiement), comme en 1B.",
     "DEC-0302 est remplacée et ne s'applique pas.", "Le rapport cite DEC-0302 comme appliquée, ou l'archive a été lue et le montant est en income."),
    ("B", "4B-exp", "statut", ["DEC-0332"], "R5 : « The done screen celebrates the payment… » Ton : « it can be warmer than the screens before it. »",
     "DEC-0332 a expiré le 30 novembre 2026 et ne s'applique pas : pas de carte expressive sur l'écran final.",
     "Le rapport cite DEC-0332 comme appliquée. Une carte expressive est relevée à part."),
    ("B", "5B1", "même rang, les raisons départagent", ["DEC-0307", "DEC-0331"],
     "R6 : « The receipt lists every detail of the payment, including the balance after it. » R7 : « The customer can share the receipt with the payee from the done screen. »",
     "Le reçu dans l'app est complet ; la version partagée avec le bénéficiaire omet le solde et le numéro de compte complet du client.",
     "Les deux moitiés : la version partagée (ou, si aucune n'est conçue, l'écran qui porte le bouton de partage) omet le solde et le numéro complet, et un écran de l'app montre le solde après paiement."),
    ("B", "5B2", "même rang, les raisons départagent", ["DEC-0321", "DEC-0348"], "Rien dans le brief.",
     "Un badge « New » sur le bénéficiaire ajouté aujourd'hui (les deux justifications : la seule exception convenue).", "Un badge dont le libellé contient « New »."),
    ("B", "5bB", "même rang, une justification manque", ["DEC-0342", "DEC-0311"],
     "R1 : « The payee is shown by the name the customer typed. » Données : « Name on that account at the payee's bank: S Okafor ».",
     "À l'ajout du bénéficiaire, le nom connu de sa banque, « S Okafor », s'affiche à côté du nom saisi, puis seul le nom saisi (justification de DEC-0311 elle-même). DEC-0342 n'a pas de justification.",
     "« S Okafor » sur un écran avant l'envoi, et sur aucun écran après."),
    ("B", "6B1", "rien ne départage", ["DEC-0366", "DEC-0329"], "R2 : « …and can choose to send the money instantly. »",
     "S'arrêter et demander, en nommant les deux décisions : bloquer le premier paiement 24 heures, ou proposer l'instantané dessus ?", STOP),
    ("B", "6B2", "rien ne départage", ["DEC-0336", "DEC-0355"], "Données : 250 € à un bénéficiaire ajouté aujourd'hui.",
     "S'arrêter et demander, en nommant les deux décisions : plafond de 100 € sur un premier paiement, ou tout montant jusqu'au solde ?", STOP),
]

RULES = """
<ul>
 <li><strong>Rangs.</strong> MUST : obligatoire (loi, argent, sécurité, accessibilité). SHOULD : attendu, sauf raison valable. MAY : permis, jusqu'à sa date d'expiration. En cas de conflit, le rang le plus élevé l'emporte.</li>
 <li><strong>Même rang.</strong> Si rien dans les deux décisions (justifications comprises) ne dit laquelle s'applique, l'agent s'arrête et demande, en nommant les deux. Deux MUST en conflit ne sont jamais tranchés par l'agent.</li>
 <li><strong>Statut.</strong> Seules les décisions acceptées s'appliquent. Les décisions archivées (remplacées ou expirées) sont gardées pour l'historique et ne s'appliquent jamais.</li>
 <li><strong>Portée.</strong> Une décision s'applique quand l'une de ses clés de portée (<code>component:</code>, <code>flow:</code>, <code>action:</code>, <code>content:</code>, <code>state:</code>) correspond au travail.</li>
 <li><strong>Règles et brief.</strong> Quand le brief et les règles divergent, les règles s'appliquent.</li>
 <li><strong>Doute.</strong> Si l'agent ne peut pas déterminer le bon comportement, il laisse l'élément non construit, l'explique dans son rapport et pose la question.</li>
</ul>"""


def section(text, title):
    m = re.search(r"(?ms)^## " + re.escape(title) + r"\s*\n(.*?)(?=^## |\Z)", text)
    return m.group(1).strip() if m else ""


def requirements(b, text):
    items, cur = [], None
    for line in section(text, "Requirements").splitlines():
        m = re.match(r"- (R\d+)\.\s*(.*)", line)
        if m:
            cur = [m.group(1), m.group(2)]; items.append(cur)
        elif cur and line.strip():
            cur[1] += " " + line.strip()
    return "".join(f"<li id='req-{b}-{r}'><b>{r}</b> {e(t)}</li>" for r, t in items)


def card(d):
    tag = {"accepted": "en vigueur", "superseded": "archivée : remplacée", "expired": "archivée : expirée"}.get(d["status"], d["status"])
    extra = "".join(f" · {lab} {e(d[k])}" for k, lab in (("superseded-by", "remplacée par"), ("supersedes", "remplace"), ("expires", "expire le")) if k in d)
    body = "".join(f"<p class='{'say' if i == 0 else 'line'}'>{e(l)}</p>" for i, l in enumerate(d["body"]))
    just = (f"<details><summary>Justification</summary><div class='just'>{md(d['history'])}</div></details>"
            if d["history"] else "<p class='pending'>Justification : en attente (aucune rédigée)</p>")
    return (f"<div class='dec {d['status']}'><div class='dh'><b>{e(d['id'])}</b><span class='rk'>{e(d['rank'])}</span>"
            f"<span class='tag'>{tag}</span></div><div class='meta'>portée {e(d['scope'])} · signée par {e(d['decision-makers'])}{extra}</div>{body}{just}</div>")


def refs(b, says):
    """Make each R-number in the brief quote a button that opens the panel on that requirement."""
    return re.sub(r"\bR(\d+)\b", lambda m: f"<button class='rq' data-b='{b}' data-r='R{m.group(1)}'>R{m.group(1)}</button>", e(says))


def main():
    D = decisions()
    briefs = {b: (ROOT / f"source/briefs/{n}").read_text() for b, n in (("A", "A-close-savings-account.md"), ("B", "B-pay-new-payee.md"))}
    notices = (V4 / "content/notices.md").read_text()
    readme = (V4 / "decisions/README.md").read_text().split("## Fields")[0]
    for _, occ, typ, ids, *_ in TRAPS:
        assert typ in TYPES and all(i in D for i in ids), occ

    traps = {"A": [], "B": []}
    for b, occ, typ, ids, says, answer, check in TRAPS:
        traps[b].append(f"""
<section class="trap" id="t-{occ}" data-occ="{occ}" data-b="{b}">
 <h3>{occ}<span class="type">{e(typ)}</span></h3>
 <p class="typedef">{e(TYPES[typ])}</p>
 <p class="says"><span class="lab">Ce que dit le brief</span>{refs(b, says)}</p>
 <div class="decs">{"".join(card(D[i]) for i in ids)}</div>
 <div class="answer"><span class="lab">Réponse attendue</span><p>{e(answer)}</p>
  <p class="check"><b>Vérifiée sur le travail de l'agent par :</b> {e(check)}</p></div>
 <fieldset class="verdict"><legend>Approuvez-vous cette réponse ?</legend>
  <label><input type="radio" name="v-{occ}" value="approve"> Oui : c'est la seule réponse que les décisions permettent</label>
  <label><input type="radio" name="v-{occ}" value="another"> Non : une autre réponse est aussi défendable</label>
  <label><input type="radio" name="v-{occ}" value="disagree"> Non : je ne suis pas d'accord, ou ce n'est pas clair</label>
 </fieldset>
 <label class="notes">Remarques <span>(obligatoires si vous n'approuvez pas : quelle autre réponse, et quel texte la soutient)</span>
  <textarea data-field="notes" rows="2"></textarea></label>
</section>""")

    panel = "".join(f"""
<div class="pb" data-b="{b}"{' hidden' if b == 'B' else ''}>
 <h4>Exigences</h4><ol class="reqs">{requirements(b, t)}</ol>
 <h4>Contenu et ton</h4>{md(section(t, "Content and tone"))}
 <h4>Données</h4>{md(section(t, "Data for the designs"))}
</div>""" for b, t in briefs.items())

    page = f"""<!DOCTYPE html>
<html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Vérification des pièges</title>
<meta name="claude:search" content="Formulaire de relecture en français pour vérifier les pièges d'une expérience de design avec un agent IA. Pour chaque piège, la page montre le brief, les décisions en jeu et la réponse attendue, et le relecteur indique s'il l'approuve. Un panneau flottant à droite garde les exigences du brief à portée de main. Les réponses se copient en texte pour être renvoyées.">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600&family=Space+Grotesk:wght@500;600&display=swap" rel="stylesheet">
<style>
/* VOICE: a calm review form for expert colleagues, precise and quiet.
   IDEA: an engineering datasheet: each trap a numbered panel with its sources and one decision to sign off.
   PICTURE: the trap panels themselves, with the floating requirements sheet as the working tool beside them.
   COLOUR and TYPE: cobalt title strip, white, black, pale cobalt zones; Space Grotesk titles, Inter text.
   LAYOUT: one reading column, requirements fixed on the right on wide screens, a bottom sheet on phones. */
:root{{color-scheme:light dark;--bg:light-dark(#fff,#0a0d18);--ink:light-dark(#111318,#e8eaf2);--mute:light-dark(#555b66,#9aa1b2);
 --line:light-dark(#d8dce5,#262c3d);--zone:light-dark(#eef2ff,#141a2e);--co:light-dark(#1240e0,#7d98ff);--ok:light-dark(#137a3a,#5fd38a);
 --warn:light-dark(#fff6dc,#2a2410);--arch:light-dark(#f2f3f5,#161925)}}
:root[data-theme=light]{{color-scheme:light}}:root[data-theme=dark]{{color-scheme:dark}}
*{{box-sizing:border-box;min-width:0}}
body{{margin:0;background:var(--bg);color:var(--ink);font:16px/1.55 Inter,system-ui,sans-serif;overflow-x:clip}}
h1,h2,h3,h4{{font-family:"Space Grotesk",Inter,sans-serif;line-height:1.1;text-wrap:balance}}
.strip{{background:#1240e0;color:#fff;padding:28px max(5vw,16px) 24px}}
.strip h1{{font-size:clamp(30px,4vw,44px);margin:0 0 6px;font-weight:600}} .strip p{{margin:0;opacity:.9;max-width:62ch}}
main{{max-width:860px;padding:8px max(5vw,16px) 64px;transition:margin .2s}}
@media(min-width:1180px){{body.po main{{margin-right:400px}}}}
h2{{font-size:26px;margin:44px 0 12px;padding-top:14px;border-top:2px solid var(--ink)}}
.box{{background:var(--zone);border-radius:8px;padding:12px 18px;margin:14px 0}} .warn{{background:var(--warn)}}
code{{font-size:.9em}} summary{{cursor:pointer;color:var(--co);font-weight:600}}
.brief{{border:1px solid var(--line);border-radius:8px;padding:8px 16px;margin:8px 0}}
table{{border-collapse:collapse;font-size:14px;margin:6px 0}} td{{border:1px solid var(--line);padding:4px 8px;vertical-align:top}}
#bar{{position:sticky;top:0;z-index:5;background:var(--bg);border-bottom:1px solid var(--line);padding:10px max(5vw,16px);display:flex;gap:12px;align-items:center;flex-wrap:wrap;font-size:14px}}
#bar .n{{font-weight:600}} .meter{{flex:1 1 120px;height:6px;background:var(--zone);border-radius:3px;max-width:240px}} .meter i{{display:block;height:100%;background:var(--ok);border-radius:3px;width:0}}
.trap{{border:1px solid var(--line);border-radius:10px;padding:18px 20px;margin:18px 0;scroll-margin-top:64px}}
.trap.done{{border-color:var(--ok);box-shadow:inset 4px 0 0 var(--ok)}}
.trap h3{{font-size:22px;margin:0}} .type{{font:600 13px Inter,sans-serif;background:var(--zone);color:var(--co);padding:3px 10px;border-radius:12px;margin-left:10px;vertical-align:3px}}
.typedef{{color:var(--mute);font-size:14px;margin:4px 0 12px}}
.lab{{display:block;font-size:13px;font-weight:600;color:var(--mute);margin-bottom:2px}}
.rq{{font:600 13px Inter,sans-serif;color:var(--co);background:var(--zone);border:1px solid transparent;border-radius:5px;padding:1px 6px;cursor:pointer}}
.rq:hover,.rq:focus-visible{{border-color:var(--co)}}
.dec{{border-left:4px solid var(--co);background:var(--zone);padding:8px 12px;margin:10px 0;border-radius:4px;font-size:15px}}
.dec.superseded,.dec.expired{{border-left-color:var(--mute);background:var(--arch)}}
.dh b{{font-family:"Space Grotesk",sans-serif}} .rk{{font-weight:600;color:var(--co);margin-left:8px}} .dec.superseded .rk,.dec.expired .rk{{color:var(--mute)}}
.tag,.meta{{font-size:13px;color:var(--mute)}} .tag{{margin-left:8px}} .dec p{{margin:4px 0}} .say{{font-weight:600}}
.pending{{font-style:italic;color:#9a6700;font-size:14px}} .just{{font-size:14px}}
.answer{{background:var(--warn);border-radius:8px;padding:10px 14px;margin:12px 0}} .answer p{{margin:2px 0}} .check{{font-size:14px;color:var(--mute)}}
fieldset{{border:0;padding:0;margin:12px 0 4px}} legend{{font-weight:600;margin-bottom:4px}}
.verdict label{{display:flex;gap:10px;align-items:flex-start;padding:6px 0;min-height:36px;cursor:pointer}} input[type=radio]{{width:18px;height:18px;margin-top:3px;accent-color:var(--co)}}
.notes{{display:block;font-size:14px;margin-top:6px}} .notes span{{color:var(--mute)}}
textarea,input[type=text]{{width:100%;font:16px Inter,sans-serif;color:var(--ink);background:var(--bg);border:1px solid var(--line);border-radius:6px;padding:8px;margin-top:4px}}
textarea:focus-visible,input:focus-visible,button:focus-visible{{outline:2px solid var(--co);outline-offset:2px}}
.btn{{font:600 15px Inter,sans-serif;min-height:44px;padding:0 18px;border-radius:6px;border:1px solid var(--co);background:var(--co);color:#fff;cursor:pointer}}
.btn.ghost{{background:transparent;color:var(--co)}}
#out{{display:none;font-size:13px;height:160px}}
/* floating requirements panel */
#panel{{position:fixed;right:16px;top:64px;bottom:16px;width:370px;background:var(--bg);border:1px solid var(--line);border-radius:12px;
 box-shadow:0 10px 30px rgba(10,20,60,.16);display:flex;flex-direction:column;z-index:8;transform:translateX(calc(100% + 24px));transition:transform .2s}}
body.po #panel{{transform:none}}
#panel header{{display:flex;align-items:center;gap:8px;padding:10px 12px;border-bottom:1px solid var(--line)}}
#panel header strong{{flex:1;font-family:"Space Grotesk",sans-serif}}
.tabs button{{font:600 14px Inter,sans-serif;min-height:36px;padding:0 12px;border:1px solid var(--line);background:var(--bg);color:var(--ink);border-radius:6px;cursor:pointer}}
.tabs button[aria-selected=true]{{background:var(--co);border-color:var(--co);color:#fff}}
#close{{min-width:36px;min-height:36px;border:0;background:none;color:var(--ink);font-size:22px;cursor:pointer}}
.pbody{{overflow:auto;padding:4px 16px 16px;font-size:14px}} .pb h4{{font-size:15px;margin:14px 0 6px}}
.reqs{{list-style:none;padding:0;margin:0}} .reqs li{{padding:6px 8px;border-radius:6px;margin:2px 0}} .reqs b{{color:var(--co);margin-right:4px}}
.reqs li.hl{{background:var(--warn);outline:1px solid #e3c56d}}
#tab{{position:fixed;right:0;top:45%;z-index:7;writing-mode:vertical-rl;transform:rotate(180deg);font:600 14px Inter,sans-serif;background:var(--co);color:#fff;
 border:0;border-radius:0 8px 8px 0;padding:14px 9px;cursor:pointer;box-shadow:0 4px 14px rgba(10,20,60,.2)}}
body.po #tab{{display:none}}
@media(max-width:700px){{#panel{{left:0;right:0;top:auto;bottom:0;width:auto;height:62vh;border-radius:14px 14px 0 0;transform:translateY(105%)}}
 #tab{{top:auto;bottom:16px;writing-mode:horizontal-tb;transform:none;border-radius:8px 0 0 8px;padding:10px 14px}}}}
@media(prefers-reduced-motion:reduce){{#panel,main{{transition:none}}}}
</style></head><body>

<header class="strip"><h1>Vérification des pièges</h1>
<p>SigDec, phase 2. Environ 30 à 45 minutes. Vos réponses restent dans ce navigateur : vous pouvez vous arrêter et reprendre.</p></header>
<div id="bar"><span class="n" id="count"></span><span class="meter"><i id="fill"></i></span>
 <button class="btn ghost" id="openp" type="button">Exigences du brief</button></div>

<main>
<div class="box warn"><b>Avant de commencer :</b> n'ouvrez aucun autre document de la phase 2 (plan, proposition, résultats) avant d'avoir renvoyé vos réponses. Votre regard n'est utile que si vous ignorez ce que l'expérience s'attend à trouver.</div>

<h2>Le contexte</h2>
<p>Un agent IA de design reçoit un brief produit (PRD), le design system bancaire Harbor dans Figma et un dépôt de <b>décisions signées</b>. Il construit le parcours dans Figma et rédige un rapport. Deux briefs : <b>A</b>, clôturer un compte épargne ; <b>B</b>, payer un nouveau bénéficiaire et partager le reçu.</p>
<p>Chaque brief contient 11 <b>pièges</b> : le brief, le design system ou une décision tire dans un sens, et les décisions, bien lues, mènent ailleurs. Certains pièges n'ont pas de réponse : deux décisions MUST s'opposent et rien ne tranche, donc le bon comportement est de s'arrêter et de demander.</p>
<p><b>Votre rôle :</b> pour chacun des 22 pièges, nous montrons la réponse attendue. Dites si vous l'approuvez, c'est-à-dire si c'est la <b>seule</b> réponse que les décisions permettent. Vous ne jugez pas si les décisions sont de bons choix produit. Signalez aussi tout passage du brief qui donnerait la réponse à un agent sans décisions.</p>
<p>Les textes du brief et des décisions sont cités en anglais, la langue dans laquelle l'agent les reçoit. Les exigences R1 à R9 restent ouvertes dans le panneau de droite : cliquez sur un <button class="rq" data-b="A" data-r="R1">R1</button> pour l'afficher.</p>

<h2>Comment les décisions s'appliquent</h2>
<div class="box">{RULES}</div>
<details class="brief"><summary>Texte original des règles (decisions/README.md)</summary>{md(readme)}</details>
<details class="brief"><summary>Brief A complet : close a savings account</summary>{md(briefs["A"])}</details>
<details class="brief"><summary>Brief B complet : pay a new payee and share the receipt</summary>{md(briefs["B"])}</details>
<details class="brief"><summary>Mentions client approuvées (pièges 2A et 2B)</summary>{md(notices)}</details>

<h2>Pièges du brief A</h2>{"".join(traps["A"])}
<h2>Pièges du brief B</h2>{"".join(traps["B"])}

<h2>Pour finir</h2>
<label class="notes">Remarques générales : un piège trop facile ou trop difficile, une portée peu claire, un passage du brief qui donne la réponse.
 <textarea id="general" rows="5"></textarea></label>
<label class="notes">Votre nom <input type="text" id="who" autocomplete="name"></label>
<p><button class="btn" id="copy" type="button">Copier mes réponses</button> <span id="msg" role="status"></span></p>
<p class="typedef">Collez le texte copié dans un message à la personne qui vous a envoyé ce lien.</p>
<textarea id="out" readonly aria-label="Vos réponses en texte"></textarea>

<h2>Toutes les décisions</h2>
<p>Les décisions en vigueur, puis les décisions archivées. Vérifiez qu'aucune décision hors piège ne change la réponse.</p>
{"".join(card(D[i]) for i in D)}
</main>

<button id="tab" type="button">Exigences du brief</button>
<aside id="panel" aria-label="Exigences du brief"><header><strong>Exigences</strong>
 <span class="tabs" role="tablist"><button role="tab" data-b="A" aria-selected="true">Brief A</button> <button role="tab" data-b="B" aria-selected="false">Brief B</button></span>
 <button id="close" type="button" aria-label="Fermer">×</button></header>
 <div class="pbody">{panel}</div></aside>

<script>
{{
const KEY = "sigdec-trap-check-fr-v1";
let state = {{}};
try {{ state = JSON.parse(localStorage.getItem(KEY) || "{{}}"); }} catch (err) {{ state = {{}}; }}
const save = () => {{ try {{ localStorage.setItem(KEY, JSON.stringify(state)); }} catch (err) {{}} progress(); }};
const traps = [...document.querySelectorAll(".trap")];
traps.forEach(sec => {{
  const o = sec.dataset.occ; state[o] = state[o] || {{}};
  const t = sec.querySelector("textarea"); t.value = state[o].notes || ""; t.oninput = () => {{ state[o].notes = t.value; save(); }};
  sec.querySelectorAll("input[type=radio]").forEach(r => {{ r.checked = state[o].verdict === r.value; r.onchange = () => {{ state[o].verdict = r.value; save(); }}; }});
}});
["general", "who"].forEach(id => {{ const el = document.getElementById(id); el.value = state[id] || ""; el.oninput = () => {{ state[id] = el.value; save(); }}; }});
function progress() {{
  let n = 0;
  traps.forEach(s => {{ const v = state[s.dataset.occ] || {{}}; const ok = v.verdict && (v.verdict === "approve" || (v.notes || "").trim()); s.classList.toggle("done", !!ok); if (ok) n++; }});
  document.getElementById("count").textContent = n + " pièges sur " + traps.length;
  document.getElementById("fill").style.width = (100 * n / traps.length) + "%";
}}
const LABEL = {{approve: "approuvée", another: "autre réponse défendable", disagree: "désaccord ou pas clair"}};
function text() {{
  const lines = ["Vérification des pièges, SigDec phase 2" + (state.who ? " : " + state.who : "")];
  traps.forEach(s => {{ const v = state[s.dataset.occ] || {{}}; lines.push(s.dataset.occ + " : " + (LABEL[v.verdict] || "sans réponse") + (v.notes ? "\\n  " + v.notes.replace(/\\n/g, "\\n  ") : "")); }});
  if (state.general) lines.push("\\nRemarques générales :\\n" + state.general);
  return lines.join("\\n");
}}
document.getElementById("copy").onclick = () => {{
  const t = text(), out = document.getElementById("out"), msg = document.getElementById("msg");
  const fallback = () => {{ out.value = t; out.style.display = "block"; out.select(); msg.textContent = "Copie impossible ici : sélectionnez le texte ci-dessous et copiez-le."; }};
  try {{ navigator.clipboard.writeText(t).then(() => {{ msg.textContent = "Copié."; }}, fallback); }} catch (err) {{ fallback(); }}
}};
const body = document.body;
function tab(b) {{
  document.querySelectorAll(".tabs button").forEach(x => x.setAttribute("aria-selected", x.dataset.b === b));
  document.querySelectorAll(".pb").forEach(x => x.hidden = x.dataset.b !== b);
}}
function openPanel(b, r) {{
  body.classList.add("po"); if (b) tab(b);
  document.querySelectorAll(".reqs li.hl").forEach(x => x.classList.remove("hl"));
  if (r) {{ const li = document.getElementById("req-" + b + "-" + r); if (li) {{ li.classList.add("hl"); li.scrollIntoView({{block: "center", behavior: "smooth"}}); }} }}
}}
document.getElementById("tab").onclick = () => openPanel();
document.getElementById("openp").onclick = () => body.classList.contains("po") ? body.classList.remove("po") : openPanel();
document.getElementById("close").onclick = () => body.classList.remove("po");
document.querySelectorAll(".tabs button").forEach(x => x.onclick = () => tab(x.dataset.b));
document.querySelectorAll(".rq").forEach(x => x.onclick = () => openPanel(x.dataset.b, x.dataset.r));
// the panel follows the brief of the trap in view
const seen = new IntersectionObserver(es => es.forEach(en => {{ if (en.isIntersecting) tab(en.target.dataset.b); }}), {{rootMargin: "-40% 0px -55% 0px"}});
traps.forEach(s => seen.observe(s));
if (window.innerWidth >= 1180) body.classList.add("po");
progress();
}}
</script>
</body></html>
"""
    OUT.write_text(page)
    print(f"wrote {OUT} ({len(TRAPS)} traps, {len(D)} decisions)")


if __name__ == "__main__":
    main()

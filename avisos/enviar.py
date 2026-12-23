"""Envia els avisos de l'app de visites. L'executa GitHub Actions cada 30 minuts.

- Visitant: avís el dia abans a partir de les 20 h i avís 2 hores abans.
- Administradors: resum de les visites de l'endemà, un cop al dia a partir de les 20 h.
- Peticions: avís als admins quan n'arriba una; avís a la persona quan la Maki la confirma
  o la rebutja; les peticions noves ('pendent') que no s'han confirmat 3 hores abans s'anul·len soles.
  (Les visites antigues sense camp 'estat' es mostren pendents però no s'anul·len soles.)

És "de recuperació": si GitHub s'endarrereix o se salta una execució, la següent
envia el que faltava. Cada avís es marca (avis1 / avis2) perquè no es repeteixi.
Credencial: variable d'entorn FIREBASE_SA amb el JSON del compte de servei.
"""
import json
import os
from datetime import datetime, timedelta, time
from zoneinfo import ZoneInfo

import firebase_admin
from firebase_admin import credentials, firestore, messaging

TZ = ZoneInfo("Europe/Madrid")
APP_URL = os.environ.get("APP_URL", "")

TXT = {
    "ca": {
        "dia": "Recorda: demà {dia} tens visita de {h1} a {h2}.",
        "2h": "Avui tens visita de {h1} a {h2}. Fins ara!",
        "resum_t": "Visites de demà",
        "resum_buit": "Demà no hi ha cap visita apuntada.",
        "nova_t": "Nova visita apuntada",
        "nova": "{nom}{pers} · {dia} {d} de {h1} a {h2}",
        "vist": "{admin} ha vist la teva visita de {dia} a les {h1}.",
        "hisera": "{admin} hi serà {dia} a les {h1}. Fins aviat!",
        "baixa_t": "Visita desapuntada",
        "baixa": "{nom} s'ha desapuntat · {dia} {d} a les {h1}",
        "anul_t": "Visita anul·lada",
        "anul": "S'ha anul·lat la teva visita de {dia} a les {h1}. Motiu: {motiu}. Obre l'app per veure'n més.",
        "mot": {"salut": "salut", "estabilitat": "estabilitat", "familia": "preferència familiar", "altres": "altres motius", "temps": "no s'ha pogut confirmar a temps"},
        "peti_t": "Nova petició de visita",
        "peti": "{nom}{pers} · {dia} {d} de {h1} a {h2}. Cal confirmar-la a l'app.",
        "conf_t": "Visita confirmada",
        "conf": "La teva visita de {dia} a les {h1} està confirmada. Fins aviat!",
        "rebuig_t": "Petició no confirmada",
        "rebuig": "No s'ha pogut confirmar la teva petició de {dia} a les {h1}. Motiu: {motiu}. Pots triar un altre moment a l'app.",
    },
    "es": {
        "dia": "Recuerda: mañana {dia} tienes visita de {h1} a {h2}.",
        "2h": "Hoy tienes visita de {h1} a {h2}. ¡Hasta ahora!",
        "resum_t": "Visitas de mañana",
        "resum_buit": "Mañana no hay ninguna visita apuntada.",
        "nova_t": "Nueva visita apuntada",
        "nova": "{nom}{pers} · {dia} {d} de {h1} a {h2}",
        "vist": "{admin} ha visto tu visita del {dia} a las {h1}.",
        "hisera": "{admin} estará el {dia} a las {h1}. ¡Hasta pronto!",
        "baixa_t": "Visita cancelada",
        "baixa": "{nom} se ha borrado · {dia} {d} a las {h1}",
        "anul_t": "Visita anulada",
        "anul": "Se ha anulado tu visita del {dia} a las {h1}. Motivo: {motiu}. Abre la app para ver más.",
        "mot": {"salut": "salud", "estabilitat": "estabilidad", "familia": "preferencia familiar", "altres": "otros motivos", "temps": "no se ha podido confirmar a tiempo"},
        "peti_t": "Nueva petición de visita",
        "peti": "{nom}{pers} · {dia} {d} de {h1} a {h2}. Hay que confirmarla en la app.",
        "conf_t": "Visita confirmada",
        "conf": "Tu visita del {dia} a las {h1} está confirmada. ¡Hasta pronto!",
        "rebuig_t": "Petición no confirmada",
        "rebuig": "No se ha podido confirmar tu petición del {dia} a las {h1}. Motivo: {motiu}. Puedes elegir otro momento en la app.",
    },
}
DIES = {
    "ca": ["dilluns", "dimarts", "dimecres", "dijous", "divendres", "dissabte", "diumenge"],
    "es": ["lunes", "martes", "miércoles", "jueves", "viernes", "sábado", "domingo"],
}


def carregar_clau(text):
    """Llegeix el JSON del compte de servei i repara la clau privada si s'ha
    desfet en copiar-la (salts de línia perduts o convertits en text)."""
    import re
    sa = json.loads(text.strip())
    pk = sa.get("private_key", "").replace(chr(92) + "n", chr(10))
    m = re.search(r"-----BEGIN ([A-Z ]+)-----(.*?)-----END \1-----", pk, re.S)
    if m:
        body = re.sub(r"[^A-Za-z0-9+/=]", "", m.group(2))
        rows = "\n".join(body[i:i + 64] for i in range(0, len(body), 64))
        pk = f"-----BEGIN {m.group(1)}-----\n{rows}\n-----END {m.group(1)}-----\n"
    sa["private_key"] = pk
    return sa


def hh(h):
    return f"{h:02d}:00"


def fi(h):
    # La franja de les 19:00 acaba a les 19:30 (hora de tancament del centre)
    return "19:30" if h == 19 else hh(h + 1)


def main():
    firebase_admin.initialize_app(credentials.Certificate(carregar_clau(os.environ["FIREBASE_SA"])))
    db = firestore.client()
    now = datetime.now(TZ)
    avui = now.date()
    dema = avui + timedelta(days=1)
    s_avui, s_dema = avui.isoformat(), dema.isoformat()

    cfg = (db.document("config/general").get().to_dict() or {})
    titol = cfg.get("titol") or "Visites"
    tokens = {d.id: d.to_dict() for d in db.collection("tokens").stream()}

    def lang(uid):
        L = (tokens.get(uid) or {}).get("idioma")
        return L if L in TXT else "ca"

    def send(uid, body, title=titol):
        tk = tokens.get(uid)
        if not tk or not tk.get("token"):
            return 0
        msg = messaging.Message(
            token=tk["token"],
            notification=messaging.Notification(title=title, body=body),
            webpush=messaging.WebpushConfig(
                fcm_options=messaging.WebpushFCMOptions(link=APP_URL) if APP_URL else None,
            ),
        )
        try:
            messaging.send(msg)
            return 1
        except (messaging.UnregisteredError, messaging.SenderIdMismatchError):
            db.document(f"tokens/{uid}").delete()
            tokens.pop(uid, None)
            print("token caducat esborrat")
        except Exception as e:  # un error amb un mòbil no ha d'aturar la resta
            print(f"error enviant un avís: {type(e).__name__}")
        return 0

    # Peticions sense confirmar 3 hores abans: s'anul·len soles i s'avisa la persona (via 'anulacions').
    for doc in db.collection("visites").where("data", ">=", s_avui).stream():
        v = doc.to_dict()
        if v.get("estat") != "pendent":
            continue
        y, m, d = map(int, v["data"].split("-"))
        if datetime(y, m, d, v["hora"], tzinfo=TZ) - now <= timedelta(hours=3):
            db.collection("anulacions").add({"vid": doc.id, "uid": v.get("uid"), "data": v["data"], "hora": v["hora"],
                                             "nom": v.get("nom", ""), "motiu": "temps", "tipus": "rebuig", "missatge": "",
                                             "creat": firestore.SERVER_TIMESTAMP})
            doc.reference.delete()
            print("petició sense confirmar anul·lada")

    visites = list(db.collection("visites").where("data", "in", [s_avui, s_dema]).stream())
    enviats = 0
    for doc in visites:
        v = doc.to_dict()
        y, m, d = map(int, v["data"].split("-"))
        inici = datetime(y, m, d, v["hora"], tzinfo=TZ)
        if now >= inici or v.get("estat") != "confirmada":
            continue  # els recordatoris només per a visites confirmades
        uid = v.get("uid")
        L = lang(uid)
        h1, h2 = hh(v["hora"]), fi(v["hora"])
        creat = v.get("creat")
        recent = creat is not None and (now - creat.astimezone(TZ)) < timedelta(minutes=45)
        upd = {}
        # Avís del dia abans (a partir de les 20 h del dia anterior)
        if not v.get("avis1"):
            t1 = datetime.combine(inici.date() - timedelta(days=1), time(20, 0), TZ)
            if now >= t1:
                if inici - now > timedelta(hours=3) and not recent:
                    enviats += send(uid, TXT[L]["dia"].format(dia=DIES[L][inici.weekday()], h1=h1, h2=h2))
                upd["avis1"] = True
        # Avís 2 hores abans
        if not v.get("avis2") and now >= inici - timedelta(hours=2):
            if not recent:
                enviats += send(uid, TXT[L]["2h"].format(h1=h1, h2=h2))
            upd["avis2"] = True
        if upd:
            doc.reference.update(upd)

    # Resum diari per als administradors
    estat_ref = db.document("config/estat")
    estat = estat_ref.get().to_dict() or {}
    if now.hour >= 20 and estat.get("resum") != s_avui:
        de_dema = sorted((x.to_dict() for x in visites if x.to_dict()["data"] == s_dema and x.to_dict().get("estat") == "confirmada"),
                         key=lambda x: (x["hora"], x.get("n", 0)))
        for uid, tk in list(tokens.items()):
            if not tk.get("admin"):
                continue
            L = lang(uid)
            if de_dema:
                body = "\n".join(f"{hh(x['hora'])} {x.get('nom', '')}"
                                 + (f" ({x['persones']})" if x.get("persones", 1) > 1 else "") for x in de_dema)
            else:
                body = TXT[L]["resum_buit"]
            enviats += send(uid, body, title=f"{TXT[L]['resum_t']} · {DIES[L][dema.weekday()]}")
        estat_ref.set({"resum": s_avui}, merge=True)

    # Avís als administradors de cada visita nova (catch-up: les que no s'han avisat encara)
    futures = list(db.collection("visites").where("data", ">=", s_avui).stream())
    admins = [u for u, tk in tokens.items() if tk.get("admin")]
    for doc in futures:
        v = doc.to_dict()
        if v.get("avisAdmin"):
            continue
        creat = v.get("creat")
        recent = creat is not None and (now - creat.astimezone(TZ)) < timedelta(hours=12)
        if recent:
            y, m, d = map(int, v["data"].split("-"))
            dt = datetime(y, m, d, tzinfo=TZ)
            for uid in admins:
                L = lang(uid)
                pers = f" ({v['persones']})" if v.get("persones", 1) > 1 else ""
                k = "nova" if v.get("estat") == "confirmada" else "peti"
                enviats += send(uid, TXT[L][k].format(nom=v.get("nom", ""), pers=pers, dia=DIES[L][dt.weekday()], d=d,
                                                      h1=hh(v["hora"]), h2=fi(v["hora"])), title=TXT[L][k + "_t"])
        doc.reference.update({"avisAdmin": True})

    # Validació suau: avisar el visitant quan un admin marca "Vist" o "Jo hi seré"
    def visita_text(v):
        y, m, d = map(int, v["data"].split("-"))
        return datetime(y, m, d, tzinfo=TZ).weekday(), hh(v["hora"])
    for mdoc in db.collection("marques").stream():
        mk = mdoc.to_dict()
        if mk.get("notif"):
            continue
        vs = db.document(f"visites/{mdoc.id}").get()
        if vs.exists and vs.to_dict().get("data", "") >= s_avui:
            v = vs.to_dict(); L = lang(v.get("uid")); wd, h1 = visita_text(v)
            enviats += send(v.get("uid"), TXT[L]["vist"].format(admin=mk.get("nom") or "La família", dia=DIES[L][wd], h1=h1))
        mdoc.reference.update({"notif": True})
    for pdoc in db.collection("presencia").stream():
        pr = pdoc.to_dict()
        if pr.get("notif"):
            continue
        data, hora = pdoc.id.rsplit("_", 1)
        if data >= s_avui:
            for vdoc in db.collection("visites").where("data", "==", data).stream():
                v = vdoc.to_dict()
                if str(v.get("hora")) != hora:
                    continue
                L = lang(v.get("uid")); wd, h1 = visita_text(v)
                enviats += send(v.get("uid"), TXT[L]["hisera"].format(admin=pr.get("nom") or "La família", dia=DIES[L][wd], h1=h1))
        pdoc.reference.update({"notif": True})

    # Anul·lacions fetes per un admin: avisar la persona afectada
    for adoc in db.collection("anulacions").stream():
        an = adoc.to_dict()
        if an.get("notif"):
            continue
        if an.get("data", "") >= s_avui and an.get("uid"):
            L = lang(an["uid"]); y, m, d = map(int, an["data"].split("-"))
            wd = datetime(y, m, d, tzinfo=TZ).weekday()
            k = "rebuig" if an.get("tipus") == "rebuig" else "anul"
            enviats += send(an["uid"], TXT[L][k].format(dia=DIES[L][wd], h1=hh(an["hora"]), motiu=TXT[L]["mot"].get(an.get("motiu"), an.get("motiu", ""))), title=TXT[L][k + "_t"])
        adoc.reference.update({"notif": True})

    # Confirmacions de la Maki: avisar la persona i esborrar la nota
    for cdoc in db.collection("confirmacions").stream():
        cf = cdoc.to_dict()
        if cf.get("data", "") >= s_avui and cf.get("uid") and isinstance(cf.get("hora"), int):
            L = lang(cf["uid"]); y, m, d = map(int, cf["data"].split("-"))
            wd = datetime(y, m, d, tzinfo=TZ).weekday()
            body = TXT[L]["conf"].format(dia=DIES[L][wd], h1=hh(cf["hora"]))
            ms = db.document(f"missatges/{cdoc.id}").get().to_dict() or {}
            if ms.get("text") and ms.get("uid") == cf["uid"]:
                body += f"\n{ms.get('nom') or 'Maki'}: {ms['text']}"
            enviats += send(cf["uid"], body, title=TXT[L]["conf_t"])
        cdoc.reference.delete()

    # Visitants que anul·len la seva pròpia visita: avisar els administradors i esborrar la nota
    for bdoc in db.collection("baixes").stream():
        bx = bdoc.to_dict()
        if bx.get("data", "") >= s_avui and isinstance(bx.get("hora"), int):
            y, m, d = map(int, bx["data"].split("-"))
            wd = datetime(y, m, d, tzinfo=TZ).weekday()
            for uid in admins:
                L = lang(uid)
                enviats += send(uid, TXT[L]["baixa"].format(nom=bx.get("nom", ""), dia=DIES[L][wd], d=d, h1=hh(bx["hora"])), title=TXT[L]["baixa_t"])
        bdoc.reference.delete()

    print(f"{now:%Y-%m-%d %H:%M} · visites revisades: {len(visites)} · avisos enviats: {enviats}")


if __name__ == "__main__":
    main()

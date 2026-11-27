#!/usr/bin/env python3
"""Génère le site « Au parfum des chevaux ».

Usage :  python3 build.py
Toutes les pages HTML sont (re)créées à la racine du dossier.
Pour modifier un texte, un tarif ou un lien : changez-le ici, puis relancez le script.
"""
import os
from html import escape

# ---------------------------------------------------------------------------
# RÉGLAGES — à adapter
# ---------------------------------------------------------------------------
NOM_SITE = "Au parfum des chevaux"
TEL = "07 87 76 54 82"
TEL_LIEN = "+33787765482"
EMAIL = "contact.auparfumdeschevaux@gmail.com"
LIEU = "Métropole et La Réunion"
SIRET = "539 073 361 00054"
NDE = "04973486797"
FACEBOOK = "https://www.facebook.com/peter.karine/"
INSTAGRAM = "https://www.instagram.com/karyne_peter_equiilibre/"
LINKEDIN = "https://www.linkedin.com/in/karine-peter"

# Lien d'inscription aux stages et formations (HelloAsso, Billetweb, Calendly…).
# Laissez vide pour que les boutons « S'inscrire » ouvrent un e-mail.
LIEN_INSCRIPTION = ""

# Formulaire newsletter Brevo : collez ici l'adresse « action » du formulaire
# fourni par Brevo (Contacts > Formulaires > Partager > Code HTML).
# Laissez vide tant que le compte Brevo n'est pas prêt : le bouton ouvrira un e-mail.
BREVO_ACTION = ""

IMG = "images/"
LOGO = IMG + "logo-embleme.png"
LOGO_COMPLET = IMG + "logo-karine-peter.jpg"

# ---------------------------------------------------------------------------
# Outils
# ---------------------------------------------------------------------------
def mailto(sujet):
    return f"mailto:{EMAIL}?subject={sujet.replace(' ', '%20')}"

def lien_inscription(titre):
    return LIEN_INSCRIPTION or mailto("Inscription : " + titre)

def ul(items):
    return "<ul>" + "".join(f"<li>{i}</li>" for i in items) + "</ul>"

def paras(*ps):
    return "".join(f"<p>{p}</p>" for p in ps)

def tarifs(lignes):
    rows = ""
    for l in lignes:
        lib, prix = l[0], l[1]
        note = f"<small>{l[2]}</small>" if len(l) > 2 else ""
        rows += f"<tr><td>{lib}{note}</td><td>{prix}</td></tr>"
    return f'<table class="tarifs">{rows}</table>'

def infos(items):
    return '<div class="infos">' + "".join(
        f'<div class="info"><strong>{t}</strong><p>{d}</p></div>' for t, d in items) + "</div>"

def img(nom, alt="", cls="", lazy=True):
    c = f' class="{cls}"' if cls else ""
    l = ' loading="lazy"' if lazy else ""
    return f'<img src="{IMG}{nom}" alt="{escape(alt)}"{c}{l} decoding="async">'

ICONES = {
    "facebook": '<svg viewBox="0 0 24 24"><path d="M13.5 22v-8h2.7l.4-3.2h-3.1V8.8c0-.9.3-1.6 1.6-1.6h1.7V4.4c-.3 0-1.3-.1-2.5-.1-2.5 0-4.1 1.5-4.1 4.2v2.3H7.4V14h2.8v8h3.3z"/></svg>',
    "instagram": '<svg viewBox="0 0 24 24"><path d="M12 7.3A4.7 4.7 0 1 0 12 16.7 4.7 4.7 0 0 0 12 7.3zm0 7.7a3 3 0 1 1 0-6 3 3 0 0 1 0 6zm6-7.9a1.1 1.1 0 1 1-2.2 0 1.1 1.1 0 0 1 2.2 0zM21.9 8.2c-.1-1.6-.4-3-1.6-4.1-1.1-1.1-2.5-1.5-4.1-1.6C14.6 2.4 9.4 2.4 7.8 2.5 6.2 2.6 4.8 2.9 3.7 4 2.6 5.1 2.2 6.6 2.1 8.2c-.1 1.6-.1 6.8 0 8.4.1 1.6.4 3 1.6 4.1 1.1 1.1 2.5 1.5 4.1 1.6 1.6.1 6.8.1 8.4 0 1.6-.1 3-.4 4.1-1.6 1.1-1.1 1.5-2.5 1.6-4.1.1-1.6.1-6.8 0-8.4zm-2.2 10.2a3.1 3.1 0 0 1-1.7 1.7c-1.2.5-4 .4-5.3.4s-4.1.1-5.3-.4a3.1 3.1 0 0 1-1.7-1.7c-.5-1.2-.4-4-.4-5.3s-.1-4.1.4-5.3A3.1 3.1 0 0 1 6.7 6c1.2-.5 4-.4 5.3-.4s4.1-.1 5.3.4a3.1 3.1 0 0 1 1.7 1.7c.5 1.2.4 4 .4 5.3s.1 4.1-.4 5.3z"/></svg>',
    "linkedin": '<svg viewBox="0 0 24 24"><path d="M6.9 21H3.2V9h3.7v12zM5 7.4a2.1 2.1 0 1 1 0-4.3 2.1 2.1 0 0 1 0 4.3zM21 21h-3.7v-5.8c0-1.4 0-3.2-2-3.2s-2.2 1.5-2.2 3.1V21H9.4V9h3.5v1.6h.1c.5-.9 1.7-2 3.5-2 3.8 0 4.5 2.5 4.5 5.7V21z"/></svg>',
}

# ---------------------------------------------------------------------------
# Navigation
# ---------------------------------------------------------------------------
ACCOMPAGNEMENTS = [
    ("communication-animale-equides.html", "Communication animale — Équidés"),
    ("communication-animale-felins-canins.html", "Communication animale — Chats & chiens"),
    ("olfactotherapie-chevaux-de-courses.html", "Olfactothérapie — Chevaux de courses"),
    ("horse-healing.html", "Horse Healing"),
    ("olfactotherapie-humain.html", "Olfactothérapie pour l'humain"),
    ("olfactotherapie-animaux-sauvages.html", "Olfactothérapie — Refuges & animaux sauvages"),
]
FORMATIONS = [
    ("formation-module-1.html", "Olfactothérapie animale — Module I"),
    ("formation-module-2.html", "Olfactothérapie animale — Module II"),
    ("stage-animaux-totems.html", "Stage Animaux Totems"),
    ("stage-communication-animale.html", "Stage Communication animale"),
]

def entete(actif):
    def a(href, label, cls=""):
        cur = ' aria-current="page"' if href == actif else ""
        c = f' class="{cls}"' if cls else ""
        return f'<a href="{href}"{cur}{c}>{label}</a>'
    sous_acc = "".join(f"<li>{a(h, l)}</li>" for h, l in ACCOMPAGNEMENTS)
    sous_for = "".join(f"<li>{a(h, l)}</li>" for h, l in FORMATIONS)
    return f"""
<header class="entete">
  <div class="conteneur">
    <a class="marque" href="index.html" aria-label="Karine Peter — {NOM_SITE}, accueil"><img src="{LOGO}" alt="" width="50" height="50"><span><b>Karine Peter</b><small>{NOM_SITE}</small></span></a>
    <button class="burger" aria-label="Ouvrir le menu" aria-expanded="false" aria-controls="menu">
      <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M3 7h18M3 12h18M3 17h18"/></svg>
    </button>
    <ul class="menu" id="menu">
      <li>{a("index.html", "Accueil")}</li>
      <li>{a("qui-suis-je.html", "Qui suis-je")}</li>
      <li>{a("accompagnements.html", "Accompagnements")}<ul class="sous">{sous_acc}</ul></li>
      <li>{a("formations.html", "Formations & stages")}<ul class="sous">{sous_for}</ul></li>
      <li>{a("blog.html", "Blog")}</li>
      <li>{a("podcasts.html", "Podcasts")}</li>
      <li>{a("contact.html", "Prendre rendez-vous", "cta")}</li>
    </ul>
  </div>
</header>"""

def bloc_newsletter():
    if BREVO_ACTION:
        form = f"""<form method="post" action="{BREVO_ACTION}" target="_blank">
        <label class="visually-hidden" for="nl-email">Votre e-mail</label>
        <input type="email" id="nl-email" name="EMAIL" placeholder="Votre adresse e-mail" required autocomplete="email">
        <input type="text" name="email_address_check" value="" style="display:none">
        <input type="hidden" name="locale" value="fr">
        <button class="bouton blanc" type="submit">S'abonner</button>
        <p class="mention">Une lettre de temps en temps, jamais de publicité. Désinscription en un clic.</p>
      </form>"""
    else:
        form = f"""<div class="boutons"><a class="bouton blanc" href="{mailto('Inscription à la newsletter')}">S'abonner à la newsletter</a></div>
      <p class="mention">Une lettre de temps en temps, jamais de publicité. Désinscription en un clic.</p>"""
    return f"""
<section>
  <div class="conteneur">
    <div class="newsletter apparait">
      <div>
        <span class="script">Une newsletter comme une respiration</span>
        <h2>Restez informé·e</h2>
        <p>Les prochains stages, les formations et quelques mots sur le monde sensible des chevaux et des huiles essentielles.</p>
      </div>
      <div>{form}</div>
    </div>
  </div>
</section>"""

def pied():
    acc = "".join(f'<li><a href="{h}">{l}</a></li>' for h, l in ACCOMPAGNEMENTS)
    return f"""
<footer class="pied">
  <div class="conteneur">
    <div class="grille">
      <div>
        <a href="index.html"><img class="logo-complet" src="{LOGO_COMPLET}" alt="Karine Peter — Au parfum des chevaux · Horse healing · Olfactothérapie · Formation" loading="lazy"></a>
        <div class="reseaux">
          <a href="{FACEBOOK}" aria-label="Facebook" target="_blank" rel="noopener">{ICONES['facebook']}</a>
          <a href="{INSTAGRAM}" aria-label="Instagram" target="_blank" rel="noopener">{ICONES['instagram']}</a>
          <a href="{LINKEDIN}" aria-label="LinkedIn" target="_blank" rel="noopener">{ICONES['linkedin']}</a>
        </div>
      </div>
      <div><h4>Accompagnements</h4><ul>{acc}</ul></div>
      <div><h4>Le site</h4><ul>
        <li><a href="qui-suis-je.html">Qui suis-je</a></li>
        <li><a href="formations.html">Formations & stages</a></li>
        <li><a href="blog.html">Blog</a></li>
        <li><a href="podcasts.html">Podcasts</a></li>
        <li><a href="contact.html">Contact</a></li>
        <li><a href="mentions-legales.html">Mentions légales</a></li>
      </ul></div>
      <div><h4>Contact</h4><ul>
        <li>📍 {LIEU}</li>
        <li><a href="tel:{TEL_LIEN}">{TEL}</a></li>
        <li><a href="mailto:{EMAIL}">{EMAIL}</a></li>
        <li style="margin-top:14px;font-size:.85rem;color:#a9b6af">SIRET {SIRET}<br>NDE {NDE}</li>
      </ul></div>
    </div>
    <div class="feder">
      <div class="logos">
        <img src="{IMG}1b8c81_7d187606af6e4c3eb0c752f635722068.png" alt="Cofinancé par l'Union européenne" loading="lazy">
        <img src="{IMG}1b8c81_c7251a19ff2147ab94169c0a3cf0da14.jpg" alt="Région Réunion" loading="lazy">
      </div>
      <p>Ce site a été financé par l'Union européenne dans le cadre du programme FEDER-FSE+ Réunion dont l'Autorité de gestion est la Région Réunion. L'Europe s'engage à La Réunion avec le fonds FEDER.</p>
    </div>
    <div class="bas"><span>© Karine Peter — {NOM_SITE}</span><span>Les séances ne remplacent pas un suivi vétérinaire ou médical.</span></div>
  </div>
</footer>"""

SCRIPT = """
<script>
(function(){
  var b=document.querySelector('.burger'),m=document.getElementById('menu');
  b.addEventListener('click',function(){var o=m.classList.toggle('ouvert');b.setAttribute('aria-expanded',o)});
  var els=document.querySelectorAll('.apparait');
  if(!('IntersectionObserver' in window)){els.forEach(function(e){e.classList.add('visible')});return}
  var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('visible');io.unobserve(e.target)}})},{rootMargin:'0px 0px -8% 0px'});
  els.forEach(function(e){io.observe(e)});
})();
</script>"""

def page(fichier, titre, description, corps, image_partage=None, newsletter=True):
    og = f'<meta property="og:image" content="{IMG}{image_partage}">' if image_partage else ""
    html = f"""<!doctype html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(titre)}</title>
<meta name="description" content="{escape(description)}">
<meta property="og:title" content="{escape(titre)}">
<meta property="og:description" content="{escape(description)}">
{og}
<link rel="icon" href="{LOGO}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,500;0,600;1,500&family=Julius+Sans+One&family=Poiret+One&family=Raleway:ital,wght@0,400;0,500;0,600;1,400&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/style.css">
<style>.visually-hidden{{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0)}}</style>
</head>
<body>
{entete(fichier)}
<main>
{corps}
{bloc_newsletter() if newsletter else ""}
</main>
{pied()}
{SCRIPT}
</body>
</html>
"""
    with open(fichier, "w", encoding="utf-8") as f:
        f.write(html)
    print("✓", fichier)

def bandeau(image, surtitre, titre, texte, etiquettes=(), bouton=None):
    et = "".join(f"<span>{e}</span>" for e in etiquettes)
    et = f'<div class="etiquettes">{et}</div>' if et else ""
    bt = f'<a class="bouton blanc" href="{bouton[1]}">{bouton[0]}</a>' if bouton else ""
    return f"""
<div class="bandeau">
  {img(image, "", lazy=False)}
  <div class="conteneur">
    <span class="surtitre">{surtitre}</span>
    <h1>{titre}</h1>
    <p>{texte}</p>
    {et}{bt}
  </div>
</div>"""

def appel(titre, texte, bouton=("Prendre rendez-vous", "contact.html")):
    return f"""
<section class="appel fond-papier">
  <div class="conteneur apparait">
    <span class="script">Au plaisir de vous rencontrer</span>
    <h2>{titre}</h2>
    <p>{texte}</p>
    <div class="boutons" style="justify-content:center">
      <a class="bouton" href="{bouton[1]}">{bouton[0]}</a>
      <a class="bouton clair" href="tel:{TEL_LIEN}">{TEL}</a>
    </div>
  </div>
</section>"""

# ---------------------------------------------------------------------------
# PAGES
# ---------------------------------------------------------------------------
SERVICES = [
    dict(href="communication-animale-equides.html", titre="Communication animale — Équidés",
         image="096e88_c850d4b2b8f6435b8ba62f14d99bc64c.jpg",
         resume="Écouter le cheval au-delà des mots, et l'accompagner avec les huiles essentielles.", prix="Dès 95 €"),
    dict(href="communication-animale-felins-canins.html", titre="Communication animale — Chats & chiens",
         image="096e88_f05000d6e5184d63882c1615d0734e61.jpg",
         resume="Un espace de reconnexion pour les chats et chiens anxieux, sensibles ou traumatisés.", prix="Dès 85 €"),
    dict(href="olfactotherapie-chevaux-de-courses.html", titre="Chevaux de courses",
         image="11062b_f4cc7b27a68c4512940ab9cd22e4093d.jpg",
         resume="Écouter au-delà des performances : le cheval athlète reste un être sensible.", prix="Dès 150 €"),
    dict(href="horse-healing.html", titre="Horse Healing",
         image="096e88_e53736f8f369496d86889eb86e6d45a4f000.jpg",
         resume="Un soin énergétique sur table, en pleine nature, au milieu des chevaux en liberté.", prix="Dès 75 €"),
    dict(href="olfactotherapie-humain.html", titre="Olfactothérapie pour l'humain",
         image="11062b_83da14b1069e4049a63c4d4c610f35e3.jpg",
         resume="Les huiles essentielles pour traverser une émotion, un blocage, une transition.", prix="Dès 90 €"),
    dict(href="olfactotherapie-animaux-sauvages.html", titre="Refuges & animaux sauvages",
         image="11062b_4d2cbc4e24af47c4a91cb2894dce7ba1.jpg",
         resume="Un pont aromatique pour les refuges, centres de soins et parcs animaliers.", prix="Sur devis"),
]

def cartes(services):
    out = ""
    for s in services:
        out += f"""<a class="carte apparait" href="{s['href']}">
  <div class="image">{img(s['image'], s['titre'])}</div>
  <div class="corps"><div class="prix">{s.get('prix','')}</div><h3>{s['titre']}</h3><p>{s['resume']}</p><span class="lien">Découvrir →</span></div>
</a>"""
    return f'<div class="cartes">{out}</div>'

# ---------- Accueil ----------
specialites = [
    ("1b8c81_69818593a8754b4b820751b9bedf35f4.png", "Communication animale"),
    ("1b8c81_2d6f7080c0684b34881d0b244d15b9db.png", "Rééquilibrage émotionnel"),
    ("096e88_a3825af106434dbc8139ac0247d268ee.png", "Deuil animal"),
    ("1b8c81_758f61cd46fe4d7ca5506ad67761553f.png", "Olfactothérapie & aromathérapie"),
    ("1b8c81_d356f65491204a7ba1961ba32520c410.png", "Soutien émotionnel (traumas)"),
    ("096e88_5a2bc2ce8e584be8a456d3e72b893a49.png", "Libération des tensions psychosomatiques"),
    ("096e88_4a2929f90aca456ebf22ea88df547e2c.png", "Transmission de savoirs"),
    ("1b8c81_4c2eb8273da24d0bba13bf7b233a6b51.png", "Bien-être"),
]
spec_html = "".join(
    f'<div class="specialite apparait"><img src="{IMG}{i}" alt="" style="filter:brightness(0);opacity:.62" loading="lazy"><span>{t}</span></div>'
    for i, t in specialites)

accueil = f"""
<div class="heros">
  <div class="conteneur">
    <div>
      <span class="surtitre">Olfactothérapeute animalier · Spécialité équine</span>
      <h1><span class="script">Karine Peter</span>Quand les odeurs deviennent un langage</h1>
      <p class="accroche">L'olfactothérapie s'ouvre comme une voie d'accompagnement : les stimulations olfactives agissent comme des clés de régulation émotionnelle, pour l'animal comme pour l'humain.</p>
      <div class="boutons">
        <a class="bouton" href="accompagnements.html">Découvrir les accompagnements</a>
        <a class="bouton clair" href="formations.html">Formations & stages</a>
      </div>
    </div>
    <div class="heros-photo">
      {img("096e88_d0c5093afaeb4777b8c07f9fe01b602a.jpg", "Karine Peter avec un cheval", lazy=False)}
      {img("096e88_933ada4efd404697a22d35c9c3042bc5.jpg", "Cheval au milieu des feuillages", "vignette", lazy=False)}
    </div>
  </div>
</div>

<section class="fond-papier">
  <div class="conteneur">
    <div class="centre apparait" style="max-width:640px;margin:0 auto 50px">
      <span class="script">Mes valeurs</span>
      <h2>Accompagner dans le respect des rythmes de chacun</h2>
      <p style="color:var(--texte-doux)">… et de son écologie intérieure.</p>
    </div>
    <div class="trois">
      <div class="valeur apparait">{img("096e88_c529f6c5c46946628ae1b10915d4d4bd.jpg", "Balance au soleil couchant")}<div><h3>Neutralité</h3><p>Un espace ouvert et sans interférences, pour laisser s'exprimer l'essence du soin.</p></div></div>
      <div class="valeur apparait">{img("096e88_6293e1ebcaaf4510b40d94749e9b1432.jpg", "Femme et cheval front contre front")}<div><h3>Respect</h3><p>Le respect du rythme de chacun, dans un cadre souple et non directif.</p></div></div>
      <div class="valeur apparait">{img("096e88_e76bdea87e474085bc765c345374c964.jpg", "Poignée de main et chien")}<div><h3>Intégrité</h3><p>Rester alignée, en cohérence avec les principes de confidentialité.</p></div></div>
    </div>
  </div>
</section>

<section class="fond-sauge">
  <div class="conteneur">
    <div class="centre apparait">
      <span class="surtitre">Mes spécialisations</span>
      <h2>Équidés · Félidés · Canidés · Humains</h2>
    </div>
    <div class="specialites">{spec_html}</div>
  </div>
</section>

<section>
  <div class="conteneur">
    <div class="intro apparait">
      <figure>{img("096e88_fca4ff6c6d4b471da6b5bfd879dc48d0.jpg", "Séance d'olfactothérapie avec un chien")}</figure>
      <div>
        <span class="script">Olfactothérapie animale</span>
        <h2>Une voie sensible vers la transformation</h2>
        {paras(
          "Grâce à la puissance sensorielle des <strong>huiles essentielles</strong>, l'olfactothérapie nous relie à nos émotions les plus profondes. L'olfaction agit directement sur le cerveau émotionnel, permettant d'apaiser, libérer, transformer.",
          "Cette méthode s'adresse à l'humain comme à l'animal, avec une spécialisation pour les chevaux. Lors des séances, les senteurs deviennent partenaires du soin, révélatrices de ce qui demande à être accueilli.",
          "Un espace de reconnexion au vivant s'ouvre, au-delà des mots, dans une écoute sensible et intuitive.")}
        <a class="bouton" href="qui-suis-je.html">Mon parcours</a>
      </div>
    </div>
  </div>
</section>

<section class="fond-papier">
  <div class="conteneur">
    <div class="centre apparait" style="max-width:640px;margin:0 auto 50px">
      <span class="script">Mes accompagnements</span>
      <h2>Pour l'animal, pour l'humain, pour le lien</h2>
    </div>
    {cartes(SERVICES)}
  </div>
</section>

<section>
  <div class="conteneur">
    <blockquote class="citation centre apparait">« Du chaos en soi naît une étoile dansante »<cite>Friedrich Nietzsche</cite></blockquote>
  </div>
</section>

<section class="fond-papier">
  <div class="conteneur">
    <div class="intro inverse apparait">
      <figure>{img("096e88_a9346f4fea73428eb4eff91ec33e064e.jpg", "Stage avec les chevaux")}</figure>
      <div>
        <span class="script">Formations & stages</span>
        <h2>Approfondir, explorer, vivre l'expérience</h2>
        {paras(
          "Si vous souhaitez approfondir vos connaissances, explorer de nouvelles approches et vivre des expériences transformatrices, retrouvez ici les prochaines dates.",
          "Les formations et stages sont conçus pour être suivis de manière indépendante ou dans un parcours progressif, à votre rythme.")}
        <a class="bouton" href="formations.html">Voir les formations</a>
      </div>
    </div>
  </div>
</section>

<section>
  <div class="conteneur">
    <div class="centre apparait" style="margin-bottom:46px"><span class="script">Témoignages</span><h2>Ils m'ont fait confiance</h2></div>
    <div class="temoignages">
      <div class="temoignage apparait"><p>Karine est une thérapeute exceptionnelle. De l'écoute, de la sensibilité, du dévouement qui reflètent la sensibilité de son âme. Je recommande.</p><span>A. Gallo</span></div>
      <div class="temoignage apparait"><p>Les soins proposés sont d'une grande qualité. La précision de son toucher, de ses ressentis et sa justesse dans ses perceptions ne sont plus à prouver. Karine saura prendre soin de vous !</p><span>A. Lecomte</span></div>
      <div class="temoignage apparait"><p>Il est assez rare de rencontrer de vrais professionnels qui maîtrisent autant de techniques différentes et savent établir rapidement un rapport humain sain et constructif.</p><span>F. Veyrier</span></div>
    </div>
  </div>
</section>
"""
page("index.html", "Au parfum des chevaux — Karine Peter, olfactothérapie animale",
     "Karine Peter, olfactothérapeute animalier spécialité équine à La Réunion : communication animale, olfactothérapie, horse healing, formations et stages.",
     accueil, "096e88_d0c5093afaeb4777b8c07f9fe01b602a.jpg")

# ---------- Qui suis-je ----------
qui = f"""
<div class="heros">
  <div class="conteneur">
    <div>
      <span class="surtitre">Qui suis-je ?</span>
      <h1><span class="script">Karine Peter</span>Au-delà des mots, il y a une histoire</h1>
      <p class="accroche">Celle dans laquelle je me suis inscrite, dans une passion non dissimulée pour les différents règnes du vivant.</p>
    </div>
    <div class="heros-photo">
      {img("096e88_d0c5093afaeb4777b8c07f9fe01b602a.jpg", "Karine Peter avec un cheval", lazy=False)}
    </div>
  </div>
</div>
<section class="fond-papier">
  <div class="conteneur etroit contenu apparait">
    {paras(
      "Émerveillée, je me consacre à l'exploration du bien-être, de la conscience, du lien sensible entre l'humain, l'animal et les éléments.",
      "Depuis plus de <strong>30 ans</strong>, je chemine sur cette voie intérieure et, depuis <strong>10 ans</strong>, je transmets ces savoirs en tant que formatrice, avec une approche qui allie rigueur technique et profondeur humaine.",
      "Mon parcours est nourri par <strong>15 années de pratique</strong> en réflexologie, massothérapie et soins énergétiques, enrichi par une formation en aromathérapie depuis 2017.",
      "Aujourd'hui, l'<strong>olfactothérapie</strong> est devenue le cœur vivant de mon accompagnement : une approche subtile, sensorielle et émotionnelle, dédiée aussi bien aux humains qu'aux animaux — en particulier aux chevaux, avec lesquels je partage un lien profond et ancien.")}
  </div>
</section>
<section>
  <div class="conteneur">
    <div class="intro apparait">
      <figure>{img("096e88_a9346f4fea73428eb4eff91ec33e064e.jpg", "Karine Peter lors d'un stage avec les chevaux")}</figure>
      <div class="contenu">
        <span class="script">Un lien ancestral</span>
        <h2>Les chevaux, messagers du sacré</h2>
        {paras(
          "Ce lien remonte aux origines de notre humanité. Il y a plus de 30 000 ans, dans les fresques de la grotte Chauvet, les chevaux apparaissent comme des messagers du sacré, témoins d'un dialogue instinctif et respectueux entre l'homme et l'animal.",
          "À travers mes soins en horse healing, mes accompagnements olfactifs, mes stages et formations, je ravive ce lien ancestral et propose un espace de reconnexion à soi, au Vivant, et à la paix intérieure.",
          "L'eau, elle aussi, fait partie de ce langage intuitif. Mes soins aquatiques accompagnent ceux qui souhaitent plonger au cœur d'eux-mêmes, dans un espace de présence, d'accueil et de transformation.")}
      </div>
    </div>
  </div>
</section>
<section class="fond-papier">
  <div class="conteneur">
    <div class="intro inverse apparait">
      <figure>{img("096e88_27d6766d75b7404c8003bed7fd4e114a.jpg", "Soin aquatique")}</figure>
      <div class="contenu">
        <span class="script">Mon engagement</span>
        <h2>Là où la technique rencontre l'intuition</h2>
        {paras("Toujours animée par la curiosité et la recherche de sens, je m'engage à offrir des accompagnements et des formations où l'écoute respectueuse du Vivant — humain comme animal — est au centre de toute démarche.")}
        <h3>Collaborations · Complémentarité · Synergie</h3>
        {paras("Des partenariats avec des ostéopathes animaliers pour compléter leur approche structurelle et systémique.")}
      </div>
    </div>
  </div>
</section>
{appel("Faisons connaissance", "Pour une séance, une formation ou simplement une question : je vous réponds avec plaisir.")}
"""
page("qui-suis-je.html", "Qui suis-je — Karine Peter | Au parfum des chevaux",
     "Le parcours de Karine Peter : 30 ans de cheminement, 15 ans de pratique en réflexologie et soins énergétiques, olfactothérapie animale et humaine.",
     qui, "096e88_d0c5093afaeb4777b8c07f9fe01b602a.jpg")

# ---------- Accompagnements (hub) ----------
acc = f"""
{bandeau("096e88_e53736f8f369496d86889eb86e6d45a4f000.jpg", "Accompagnements", "Pour l'animal, pour l'humain, pour le lien",
         "Communication intuitive, olfactothérapie et soins énergétiques : chaque séance est unique et guidée par ce qui demande à être accueilli.")}
<section>
  <div class="conteneur">{cartes(SERVICES)}</div>
</section>
<section class="fond-papier">
  <div class="conteneur etroit centre apparait">
    <span class="script">Bon à savoir</span>
    <h2>Un complément, jamais un remplacement</h2>
    <p style="color:var(--texte-doux)">Ces accompagnements ne remplacent en aucun cas un suivi vétérinaire, comportemental ou médical : ils viennent en complément, comme un espace de compréhension et de lien.</p>
  </div>
</section>
{appel("Une question avant de réserver ?", "Chaque situation est différente. Appelez-moi ou écrivez-moi : nous verrons ensemble l'accompagnement le plus juste.")}
"""
page("accompagnements.html", "Accompagnements | Au parfum des chevaux",
     "Communication animale, olfactothérapie équine, féline et canine, chevaux de courses, horse healing, olfactothérapie pour l'humain et les refuges.",
     acc, "096e88_e53736f8f369496d86889eb86e6d45a4f000.jpg")

# ---------- Pages de service ----------
def page_service(fichier, titre_page, desc, ban, sections, grille, pratique, photo2=None, intro=None):
    corps = ban
    if intro:
        corps += f"""
<section class="fond-papier"><div class="conteneur"><div class="intro apparait">
  <figure>{img(intro[0], intro[1])}</figure>
  <div class="contenu">{intro[2]}</div>
</div></div></section>"""
    corps += f'<section><div class="conteneur">{sections}</div></section>'
    corps += f"""
<section class="fond-papier"><div class="conteneur"><div class="colonnes">
  <div class="apparait"><span class="script">Tarifs</span><h2>Grille tarifaire</h2>{grille}</div>
  <div class="apparait"><span class="script">Pratique</span><h2>Informations</h2>{pratique}</div>
</div></div></section>"""
    if photo2:
        corps += f'<section style="padding:0"><div class="conteneur"><figure class="apparait">{img(photo2, "")}</figure></div></section>'
    corps += appel("Prendre rendez-vous", "Uniquement sur rendez-vous, par téléphone ou par e-mail.")
    page(fichier, titre_page, desc, corps, ban_image(ban))

def ban_image(b):
    import re
    m = re.search(r'images/([^"]+)', b)
    return m.group(1) if m else None

def etapes(items):
    return '<div class="etapes">' + "".join(
        f'<div class="etape apparait"><h3>{t}</h3>{d}</div>' for t, d in items) + "</div>"

# Communication équidés
page_service(
  "communication-animale-equides.html", "Communication animale — Équidés | Au parfum des chevaux",
  "Communication intuitive et olfactothérapie pour les chevaux : stress, traumatismes, transitions, relation cheval-humain.",
  bandeau("11062b_8145ed19f2f64c8dbfd4abf2dc45bfbf.jpg", "Communication animale · Équidés", "Écouter au-delà des mots",
          "Accompagnement par la voie olfactive de votre cheval avec les huiles essentielles.",
          ["Huiles essentielles", "Équidés", "Équilibre"], ("Prendre rendez-vous", "contact.html")),
  f"""<div class="colonnes">
  <div class="contenu apparait">
    <span class="script">La séance</span><h2>Un espace d'expression pour votre cheval</h2>
    {paras(
      "Offrez à votre cheval un espace d'expression et de reconnaissance, là où la communication intuitive permet de mettre en lumière ce qui ne peut être dit autrement : émotions, ressentis, besoins profonds et mémoires vécues.",
      "Cette approche ouvre un espace de dialogue subtil, respectueux et non intrusif, dans lequel le cheval peut transmettre ce qu'il vit intérieurement, à son rythme, sans contrainte ni interprétation mentale.",
      "Elle agit comme un pont entre son monde intérieur et le vôtre, favorisant compréhension, apaisement et ajustements relationnels.")}
  </div>
  <div class="encadre contenu apparait">
    <h3>À qui s'adresse cette approche ?</h3>
    {ul(["Chevaux anxieux, hypersensibles ou en perte de repères",
         "Chevaux ayant vécu un traumatisme (abandon, séparation, accident, déménagement, maladie…)",
         "Situations de transition ou de fin de vie",
         "Troubles du comportement ou de la relation (tic à l'appui, tic à l'ours, tic à l'air)",
         "Douleurs articulaires, abdominales",
         "Gardiens et cavaliers souhaitant approfondir le lien avec leur cheval",
         "Toute relation cheval-humain cherchant confiance, apaisement et compréhension mutuelle"])}
  </div>
</div>
<div class="mt">
  <div class="centre apparait" style="margin:60px 0 10px"><span class="script">Déroulement</span><h2>Trois temps</h2></div>
  {etapes([
    ("Accueil & écoute", paras("Un temps de présence dédié au cheval et à son gardien : historique de vie, état émotionnel, problématique, relation humain–cheval. Un cadre sécurisant, sans attente ni projection.")),
    ("Communication & soin", paras("En présentiel, je détermine son profil avec la Médecine Traditionnelle Chinoise et lui propose des olfactions d'huiles essentielles en libre choix, selon les principes de la zoopharmacognosie. Un toucher énergétique doux peut être proposé.")),
    ("Intégration", paras("Un temps d'échange pour restituer les informations reçues et ouvrir des pistes d'évolution. ✉️ Un bilan complet vous est envoyé en PDF dans les jours suivants.")),
  ])}
</div>""",
  tarifs([("Première séance", "120 €", "Environ 1h30"), ("Séance de suivi", "95 €", "Environ 1h"),
          ("Forfait 2 séances", "210 €"), ("Forfait 3 séances", "330 €"), ("Forfait 5 séances", "550 €"),
          ("Forfait 10 séances", "950 €", "Accompagnement sur la durée, plusieurs chevaux d'une même structure, cas sensibles")]),
  infos([("Durée", "Environ 1h30, échange et intégration compris"), ("Lieu", "Sur son lieu de vie, ou à distance (photo récente)"),
         ("Déplacement", "Offert jusqu'à 15 km · 10 € de 15 à 80 km · au-delà, me consulter")]),
  intro=("096e88_c850d4b2b8f6435b8ba62f14d99bc64c.jpg", "Promenade avec les animaux", f"""<span class="script">La communication</span><h2>Images, sensations, émotions</h2>{paras(
      "La communication intuitive se déroule dans le respect total du cheval, de son rythme et de ses limites. Les perceptions peuvent se manifester sous forme d'images, de sensations, d'émotions, de mots ou d'états vibratoires.",
      "Chaque séance est unique et guidée par ce que l'animal souhaite exprimer à cet instant précis. À distance, j'utilise aussi les huiles essentielles comme soutien de l'équilibre émotionnel.")}"""))

# Félins / canins
page_service(
  "communication-animale-felins-canins.html", "Communication animale — Chats & chiens | Au parfum des chevaux",
  "Communication intuitive et olfactothérapie pour chats et chiens : stress, anxiété, traumatismes, troubles du comportement.",
  bandeau("096e88_f05000d6e5184d63882c1615d0734e61.jpg", "Communication intuitive · Félins & canins", "Respirer… pour libérer, transformer, apaiser",
          "Accompagnement de votre chat ou de votre chien avec les huiles essentielles.",
          ["Communication intuitive", "Félidés & canidés", "Équilibre"], ("Prendre rendez-vous", "contact.html")),
  f"""<div class="colonnes">
  <div class="contenu apparait">
    <span class="script">La séance</span><h2>Là où les senteurs parlent aux mémoires profondes</h2>
    {paras(
      "Offrez à votre chien ou à votre chat un espace de reconnexion intérieure, là où les senteurs réparent les blessures émotionnelles et soutiennent un retour à l'équilibre.",
      "L'olfactothérapie s'appuie sur la capacité instinctive des animaux à reconnaître ce dont ils ont besoin. À travers une sélection fine d'huiles essentielles, le soin invite à un véritable dialogue sensoriel, respectueux et subtil.",
      "Chaque séance est guidée par leur rythme, leurs besoins du moment et l'écoute attentive de leurs réactions.")}
  </div>
  <div class="encadre contenu apparait">
    <h3>🐾 Pour qui ?</h3>
    {ul(["Chiens ou chats stressés, anxieux, hypervigilants",
         "Animaux ayant vécu un traumatisme (abandon, maltraitance, déménagement, perte…)",
         "Troubles du comportement : agressivité, propreté, peurs, repli, aboiements ou miaulements excessifs",
         "Humains désireux de mieux comprendre et accompagner leur animal"])}
  </div>
</div>
<div class="centre apparait" style="margin:60px 0 10px"><span class="script">Déroulement</span><h2>Trois temps</h2></div>
{etapes([
  ("Accueil & observation", paras("Mise en confiance de l'animal et observation de son état émotionnel, postural et relationnel : son histoire, son environnement, ses liens, sa santé générale.")),
  ("Le soin", paras("Les huiles essentielles sont proposées en olfaction libre : l'animal choisit instinctivement les molécules qui lui sont bénéfiques, dans une présence calme et bienveillante.")),
  ("Intégration", paras("Observer les ajustements, partager les ressentis, proposer des pistes à prolonger à la maison. ✉️ Bilan PDF envoyé par e-mail.")),
])}""",
  tarifs([("Séance individuelle", "95 €", "Environ 1h30"), ("Séance de suivi", "85 €", "Environ 1h"),
          ("Forfait 3 séances", "275 €"), ("Forfait 5 séances", "430 €"), ("Forfait 10 séances", "800 €")]),
  infos([("Durée", "1h30 la première fois, puis environ 1h"), ("Lieu", "À domicile (indispensable pour les chats) ou à distance avec une photo"),
         ("Déplacement", "Offert jusqu'à 15 km · 10 € de 15 à 80 km · au-delà, me consulter")]),
  intro=("11062b_55e976feb9ef42ae87ff8eef2269e582.jpg", "Chat et chien", f"""<span class="script">Zoopharmacognosie</span><h2>L'animal sait ce qui lui fait du bien</h2>{paras(
      "Chaque odeur peut soutenir l'apaisement du système nerveux, rééquilibrer les émotions, accompagner la libération de mémoires traumatiques.",
      "Quand cela est juste, un toucher énergétique doux et non intrusif peut être proposé, toujours avec l'accord de l'animal. À distance, je m'appuie également sur les huiles essentielles pour l'équilibre émotionnel.")}"""))

# Chevaux de courses
page_service(
  "olfactotherapie-chevaux-de-courses.html", "Olfactothérapie — Chevaux de courses | Au parfum des chevaux",
  "Accompagnement émotionnel du cheval de course par l'olfactothérapie et la communication intuitive : stress, blessures récurrentes, perte d'engagement.",
  bandeau("11062b_f4cc7b27a68c4512940ab9cd22e4093d.jpg", "Olfactothérapie · Chevaux de courses", "Écouter au-delà des performances",
          "Accompagnement de votre cheval de courses avec les huiles essentielles.",
          ["Huiles essentielles", "Chevaux de courses", "Équilibre"], ("Prendre rendez-vous", "contact.html")),
  f"""<div class="colonnes">
  <div class="contenu apparait">
    <span class="script">Le cheval athlète</span><h2>Avant tout un être sensible</h2>
    {paras(
      "Les chevaux de course évoluent dans un environnement exigeant, rythmé, intensif. Sélectionnés pour leurs capacités physiques, leur mental et leur génétique, ils restent dotés d'une vie émotionnelle riche et d'une mémoire profonde de ce qu'ils traversent.",
      "Lorsque leurs besoins psycho-émotionnels ne peuvent s'exprimer, le cheval trouve d'autres voies pour communiquer : blessures à répétition, tensions corporelles, refus d'avancer, perte d'engagement, relation altérée ou performances en deçà de son potentiel.",
      "Cette approche propose un espace d'écoute et de reconnaissance, afin d'accompagner le cheval dans sa globalité, avec respect, finesse et conscience.")}
  </div>
  <div class="encadre contenu apparait">
    <h3>Quand faire appel à moi ?</h3>
    {ul(["Blessures récurrentes ou inexpliquées",
         "Refus, figement ou perte d'élan",
         "Performances irrégulières ou en décalage avec le potentiel physique",
         "Difficultés relationnelles avec l'entraîneur, le cavalier ou le jockey",
         "Hypersensibilité, nervosité excessive, perte de repères",
         "Tensions liées à l'intensité de l'entraînement"])}
    <p>Pour les professionnels souhaitant un regard plus fin et préventif, dans une démarche de longévité et de respect.</p>
  </div>
</div>
<div class="centre apparait" style="margin:60px 0 10px"><span class="script">Déroulement</span><h2>Trois temps</h2></div>
{etapes([
  ("Accueil & écoute", paras("Historique du cheval, contexte d'entraînement et de compétition, problématiques rencontrées, qualité de la relation humain–cheval.")),
  ("Olfactothérapie", paras("Profil établi avec la Médecine Traditionnelle Chinoise, puis olfactions d'huiles essentielles en libre choix : apaisement, régulation émotionnelle, libération des mémoires de stress, soutien face à l'entraînement.")),
  ("Intégration", paras("Restitution des informations reçues et pistes d'évolution pour le cheval comme pour son référent. ✉️ Bilan PDF envoyé par e-mail.")),
])}""",
  tarifs([("Séance individuelle", "150 €", "Environ 1h30"), ("Forfait 3 séances", "420 €"), ("Forfait 5 séances", "650 €"),
          ("Forfait 10 séances", "1 200 €", "Sur la durée ou plusieurs chevaux d'une même structure"),
          ("Demandes spécifiques", "Sur devis", "Adapté à votre structure et à vos besoins")]),
  infos([("Durée", "Environ 1h30 par séance"), ("Lieu", "Sur le lieu de vie du cheval, ou à distance (photo récente obligatoire)"),
         ("Déplacement", "Offert jusqu'à 20 km · 20 € de 20 à 150 km · 50 € au-delà · autres territoires : me consulter")]),
  intro=("11062b_680943448957496d8ebd8cabaffb0c49.jpg", "Chevaux dans la nature", f"""<span class="script">Communication intuitive</span><h2>Un pont entre deux mondes</h2>{paras(
      "La communication intuitive ouvre un dialogue non verbal, non intrusif et sans contrainte : états émotionnels sous-jacents, stress accumulé, incompréhensions relationnelles, mémoires liées à l'entraînement, aux courses, aux transports.",
      "Cette écoute repose sur une présence consciente, une grande neutralité et une absence totale de projection.")}"""))

# Horse healing
page_service(
  "horse-healing.html", "Horse Healing — soin énergétique au milieu des chevaux | Au parfum des chevaux",
  "Soin énergétique sur table en pleine nature, au milieu des chevaux en liberté : ressourcement, réalignement, bien-être.",
  bandeau("096e88_e53736f8f369496d86889eb86e6d45a4f000.jpg", "Horse Healing", "Reconnexion grâce à la sagesse du cheval",
          "Un soin énergétique sur table, en présence des chevaux.",
          ["Huiles essentielles", "Équidés", "Équilibre"], ("Prendre rendez-vous", "contact.html")),
  f"""<div class="colonnes">
  <div class="contenu apparait">
    <span class="script">La séance</span><h2>Un moment suspendu, hors du temps</h2>
    {paras(
      "Là où le vivant se déploie sans masque. La séance de horse healing est une invitation profonde à vous reconnecter à votre essence, guidée par la présence sensible et authentique des chevaux.",
      "Ce soin se déroule en extérieur, sur une table de massage. Il allie la sagesse du cheval, la puissance vibratoire des huiles essentielles, un toucher intuitif inspiré de la fasciathérapie et de l'ostéopathie douce, et une approche énergétique respectueuse de votre intégrité.",
      "Le cheval, en miroir, agit parfois sans contact, par sa seule présence ou ses mouvements spontanés.")}
  </div>
  <div class="encadre contenu apparait">
    <h3>🌀 Pour qui ?</h3>
    {paras("Toute personne en quête de réalignement intérieur, de détente profonde, ou d'un accompagnement sensible lors de périodes de transition, de fatigue émotionnelle ou de recherche de sens.")}
    <h3>👕 À prévoir</h3>
    {paras("Une tenue confortable.")}
  </div>
</div>
<div class="centre apparait" style="margin:60px 0 10px"><span class="script">Déroulement</span><h2>Trois temps</h2></div>
{etapes([
  ("Accueil & ancrage", paras("Un espace de parole en toute confidentialité pour déposer ce qui vous amène, vos intentions, vos ressentis.")),
  ("Le soin", paras("Sur la table, en lien avec les chevaux en liberté : chaque geste, chaque huile, chaque silence est ajusté à ce qui se vit. L'énergie circule, libère, harmonise.")),
  ("Intégration", paras("Un moment d'échange pour poser des mots si vous le souhaitez, accueillir les émotions, images ou sensations traversées.")),
])}""",
  tarifs([("Soin complet", "95 €", "1h30 à 2h : accueil, soin et intégration"), ("Soin complet + compte rendu PDF", "110 €"),
          ("Séance de suivi", "75 €", "Environ 1h"), ("Pack 3 séances de suivi", "210 €", "70 € la séance"),
          ("Forfait 5 séances de suivi", "340 €", "68 € la séance"), ("Option compte rendu PDF", "+15 €", "Sur n'importe quelle séance")]),
  infos([("Durée", "Prévoir 1h30 (accueil et intégration compris)"), ("Lieu", "En pleine nature, au milieu des chevaux"),
         ("Déplacement", "20 € pour une séance en dehors des journées organisées")]),
  intro=("096e88_c2319f91f8494c1b8e4c0bac8ca07efc.jpg", "Table de soin au milieu des chevaux", f"""<span class="script">L'esprit du soin</span><h2>Révéler plutôt que réparer</h2>{paras(
      "Ce soin s'inscrit dans un cadre d'écoute bienveillante, de respect du vivant et de la temporalité de chacun.",
      "Il ne cherche pas à réparer, mais à révéler, à se réaccorder à sa musique intérieure.")}"""))

# Humain
page_service(
  "olfactotherapie-humain.html", "Olfactothérapie pour l'humain | Au parfum des chevaux",
  "Consultation d'olfactothérapie en présentiel ou à distance : libération émotionnelle, peurs, blocages, sommeil, ancrage.",
  bandeau("11062b_83da14b1069e4049a63c4d4c610f35e3.jpg", "Consultation · Olfactothérapie", "Les huiles essentielles au service de l'humain",
          "Consultation en présentiel et à distance.",
          ["Libération émotionnelle", "Huiles essentielles", "Équilibre"], ("Prendre rendez-vous", "contact.html")),
  f"""<div class="colonnes">
  <div class="contenu apparait">
    <span class="script">L'approche</span><h2>Accéder à la bibliothèque de nos émotions</h2>
    {paras(
      "Grâce à nos 5 à 10 millions de neurones olfactifs, nous avons accès aux effluves les plus subtils des huiles essentielles. À travers leurs senteurs, nous pouvons toucher les couches profondes de notre être, reconnaître nos émotions, les traverser… et les transmuter.",
      "L'olfactothérapie est une approche douce et puissante à la fois, qui agit directement sur le cerveau émotionnel sans passer par la sphère cognitive. Elle permet de raviver des mémoires, d'apaiser des tensions internes et de revenir à un état de présence et d'unité intérieure.",
      "Elle ouvre un espace de dialogue sensible, instinctif et silencieux, là où les mots sont dépassés.")}
  </div>
  <div class="encadre contenu apparait">
    <h3>✨ À qui s'adresse l'olfactothérapie ?</h3>
    <p>À toute personne en quête de mieux-être, de compréhension de soi ou de transformation intérieure, qui ressent le besoin de :</p>
    {ul(["dépasser une peur, un blocage émotionnel ou un traumatisme du passé",
         "sortir d'une période d'inertie, d'apathie ou d'épisodes dépressifs",
         "retrouver un sommeil réparateur et un rythme de vie plus harmonieux",
         "retrouver stabilité, ancrage et enracinement",
         "recréer du lien avec soi-même, son corps, ses ressentis",
         "se reconnecter à sa vitalité, à sa respiration et à son essence profonde"])}
  </div>
</div>""",
  tarifs([("La séance", "90 €", "1h30 à 2h — une première rencontre en profondeur"), ("Pack 2 séances", "170 €", "Un processus en douceur, avec un suivi rapproché"),
          ("Forfait 10 séances", "750 €", "Pour les cas sensibles ou chroniques, un vrai chemin d'évolution")]),
  infos([("Durée", "1h30 à 2h"), ("Lieu", "Au cabinet, sur rendez-vous uniquement — ou à distance"), ("Horaires", "Tous les mardis de 8h à 13h")]),
  intro=("11062b_1ab4a1dc9553404fae9c8808c14e5a20.jpg", "Flacon d'huile essentielle", f"""<span class="script">Partenaires du soin</span><h2>Une reconnexion profonde au vivant</h2>{paras(
      "Lors des séances, les huiles essentielles deviennent partenaires du soin, révélatrices de ce qui demande à être libéré.",
      "L'olfactothérapie invite à une reconnexion profonde au vivant : en nous, autour de nous, et dans la relation.")}"""))

# Animaux sauvages
page_service(
  "olfactotherapie-animaux-sauvages.html", "Olfactothérapie — Refuges & animaux sauvages | Au parfum des chevaux",
  "Olfactothérapie pour refuges, centres de soins et parcs animaliers : soutien émotionnel des animaux sauvages en transition.",
  bandeau("11062b_4d2cbc4e24af47c4a91cb2894dce7ba1.jpg", "Olfactothérapie · Animaux sauvages", "Un pont aromatique pour les êtres en transition",
          "Apaiser, réguler et accompagner les animaux recueillis, blessés ou destinés à retrouver leur milieu naturel.",
          ["Huiles essentielles", "Animaux sauvages", "Équilibre"], ("Prendre contact", "contact.html")),
  f"""<div class="colonnes">
  <div class="contenu apparait">
    <span class="script">L'approche</span><h2>Pour les refuges et centres de soins</h2>
    {paras(
      "L'olfactothérapie pour les animaux sauvages s'adresse aux refuges, centres de soins et parcs animaliers accueillant des animaux recueillis, blessés, maltraités ou destinés à être relâchés.",
      "Les huiles essentielles deviennent médiatrices entre les animaux, leur environnement et leurs soigneurs, pour soutenir les émotions souvent intenses de ces périodes de transition.",
      "La régulation émotionnelle est douce et profonde, sans contrainte : uniquement par l'olfaction volontaire de l'animal.")}
  </div>
  <div class="encadre contenu apparait">
    <h3>Ce que cela apporte</h3>
    {ul(["Apaiser les traumatismes vécus",
         "Favoriser un mieux-être global",
         "Créer un lien de confiance plus stable avec les soigneurs",
         "Donner aux équipes des outils concrets pour mieux comprendre les besoins émotionnels de chaque individu"])}
  </div>
</div>""",
  tarifs([("Première séance", "190 €", "1h30 à 2h — bilan complet envoyé en PDF"), ("Pack 2 séances", "180 € / séance"),
          ("Forfait 10 séances", "1 500 €", "Recommandé pour les cas les plus sensibles")]),
  infos([("Durée", "1h30 à 2h pour la première séance"), ("Lieu", "Dans votre structure"),
         ("Déplacement", "Un échange téléphonique est indispensable pour en définir les modalités, notamment en cas de trajet en avion")]),
  intro=("9dafb33096e54f079b13676ac3241ae8.jpg", "Renard", f"""<span class="script">Le respect du sauvage</span><h2>Sans contrainte, par l'olfaction volontaire</h2>{paras(
      "Chaque animal reste libre de s'approcher, de sentir, de s'éloigner. C'est lui qui guide le soin.")}"""))

# ---------- Formations ----------
FORM_CARTES = [
    ("formation-module-1.html", "11062b_156e01188be8462497a55df06fc07cb1.jpg", "Formation", "Olfactothérapie animale — Module I",
     "Les fondations : l'odorat comme langage universel, les émotions animales, les bases de l'aromathérapie et de la sécurité, trois méthodologies croisées."),
    ("formation-module-2.html", "096e88_895c6cef3d594a718177b625459bf3cd.jpg", "Formation", "Olfactothérapie animale — Module II",
     "Le lien entre tensions corporelles et émotions : approche somato-émotionnelle, nouvelles huiles, chevaux, chats et chiens. Module autonome."),
    ("stage-communication-animale.html", "dd9a324d582b4a94a14550dbf396db0f.jpg", "Stage", "Initiation à la communication animale",
     "Une approche unique avec les huiles essentielles comme support de communication : canaux de perception, éthique, pratique."),
    ("stage-animaux-totems.html", "11062b_e42bbe0e91f2458e871d374a254d2e61.jpg", "Stage · 2 jours", "Connaissance de soi avec les animaux totems",
     "Une harmonisation sur les 7 centres énergétiques, co-animée avec Arnaud Lecomte, docteur en pharmacie et aromathérapeute."),
]
f_html = "".join(f"""<a class="formation apparait" href="{h}">{img(i, t)}<div class="corps"><span class="surtitre">{s}</span><h3>{t}</h3><p>{r}</p><span class="lien">Programme & inscription →</span></div></a>"""
                 for h, i, s, t, r in FORM_CARTES)
galerie_imgs = ["096e88_6c3d29cb2de74c06a25757d3e132053f.jpg", "096e88_a9bfc96db5314a508b8dcb9d3deed72f.jpg",
                "096e88_927235d364a74c07a876a6c5e66381cb.jpg", "096e88_715f60562790439cbd49a7ad8d9c9bf9.jpg",
                "096e88_fe93a92c1d094899a5ac3f0422a76adb.jpg", "096e88_8b7610e1c22f4c73a46b6f47ca4df511.jpg"]
formations = f"""
{bandeau("096e88_a9346f4fea73428eb4eff91ec33e064e.jpg", "Formations & stages", "Apprendre à sentir, c'est apprendre à aimer",
         "Des formations et stages à suivre de manière indépendante, ou dans un parcours progressif, à votre rythme.")}
<section>
  <div class="conteneur">
    <div class="centre apparait" style="max-width:640px;margin:0 auto 46px">
      <span class="script">Le parcours</span>
      <h2>Formations et stages</h2>
      <p style="color:var(--texte-doux)">Pour connaître les prochaines dates et vous inscrire, consultez chaque programme ou contactez-moi directement.</p>
      <div class="boutons" style="justify-content:center"><a class="bouton" href="{lien_inscription('Prochaines dates')}">Voir les prochaines dates</a></div>
    </div>
    {f_html}
  </div>
</section>
<section class="fond-papier">
  <div class="conteneur">
    <div class="centre apparait" style="margin-bottom:40px"><span class="script">En images</span><h2>Les dernières sessions</h2></div>
    <div class="galerie apparait">{"".join(img(g, "Affiche de stage ou de formation") for g in galerie_imgs)}</div>
  </div>
</section>
"""
page("formations.html", "Formations & stages | Au parfum des chevaux",
     "Formations en olfactothérapie animale (modules I et II), stage de communication animale, stage animaux totems à La Réunion.",
     formations, "096e88_a9346f4fea73428eb4eff91ec33e064e.jpg")

def page_formation(fichier, titre, desc, ban, contenu, prog_titre, programme):
    corps = ban + f'<section><div class="conteneur">{contenu}</div></section>'
    blocs = "".join(f'<div class="bloc apparait"><h3>{t}</h3>{ul(items)}</div>' for t, items in programme)
    corps += f"""
<section class="fond-papier"><div class="conteneur">
  <div class="centre apparait" style="margin-bottom:40px"><span class="script">Programme</span><h2>{prog_titre}</h2></div>
  <div class="programme">{blocs}</div>
</div></section>"""
    corps += appel("Réserver votre place", "Places limitées pour garder un cadre intime. Écrivez-moi ou appelez-moi pour connaître les prochaines dates.",
                   ("S'inscrire", lien_inscription(titre.split(" |")[0])))
    page(fichier, titre, desc, corps, ban_image(ban))

page_formation("formation-module-1.html", "Formation Olfactothérapie animale — Module I | Au parfum des chevaux",
  "Module I de la formation en olfactothérapie animale : odorat, émotions animales, aromathérapie, MTC, ostéopathie animale.",
  bandeau("11062b_156e01188be8462497a55df06fc07cb1.jpg", "Formation · Module I", "Olfactothérapie animale",
          "Aider, apaiser et accompagner vos animaux grâce aux huiles essentielles.",
          ["Huiles essentielles", "Olfactothérapie animale", "Équilibre"], ("S'inscrire", lien_inscription("Module I"))),
  f"""<div class="colonnes">
  <div class="contenu apparait">
    <span class="script">Résumé</span><h2>Les fondations de l'olfactothérapie animale</h2>
    {paras(
      "Ce premier module pose les bases de l'olfactothérapie animale, en lien étroit avec la compréhension des émotions, du langage corporel et des grands équilibres du vivant.",
      "Il introduit l'odorat comme vecteur d'information émotionnelle et relationnelle, commun à toutes les espèces, et explore la manière de le mobiliser de façon éthique, sécurisée et respectueuse chez l'animal.",
      "L'enseignement croise trois méthodologies : une approche intuitive inspirée de la communication animale ; une lecture issue de la médecine traditionnelle chinoise ; une mise en perspective avec les fondements de l'ostéopathie animale.")}
    <h3>Atelier sensoriel</h3>
    {ul(["Citron jaune (<em>Citrus limon</em>)", "Basilic tropical (<em>Ocimum basilicum</em>)", "Ylang-ylang (<em>Cananga odorata</em>)", "Lavande officinale (<em>Lavandula angustifolia</em>)"])}
  </div>
  <div class="encadre contenu apparait">
    <h3>Objectifs</h3>
    {ul(["Comprendre le rôle fondamental de l'odorat chez les animaux",
         "Identifier les principaux états émotionnels et leurs manifestations",
         "Acquérir les bases de l'olfactothérapie et de l'aromathérapie",
         "Connaître les bienfaits et les limites de l'olfactothérapie animale",
         "Utiliser les huiles essentielles de manière sécurisée et consciente",
         "S'appuyer sur la médecine traditionnelle chinoise",
         "Intégrer une lecture croisée intuitive, énergétique et ostéopathique"])}
    <h3>Vous repartez avec</h3>
    {ul(["Une base solide et structurée en olfactothérapie animale", "Des repères clairs pour accompagner votre animal", "Un book pédagogique complet en PDF"])}
  </div>
</div>""",
  "Le programme de la journée",
  [("I. L'odorat, un langage universel", ["L'odorat et les autres sens", "Spécificité de l'odorat", "L'odorat équin, canin, félin"]),
   ("II. L'olfactothérapie : généralités", ["Qu'est-ce que l'olfactothérapie ?", "Notions d'aromathérapie", "Action des huiles essentielles"]),
   ("III. L'olfactothérapie ajustée aux animaux", ["Bienfaits chez les animaux", "Comment et pourquoi elle fonctionne", "Particularités du cheval"]),
   ("IV. Les émotions", ["Définition", "Identifier les différents états émotionnels"]),
   ("V. Méthodologies", ["Intuitive / communication animale", "Médecine traditionnelle chinoise : éléments, cycles, constitution", "L'ostéopathie animale"]),
   ("VI. Atelier ludique", ["Citron jaune", "Basilic tropical", "Ylang-ylang", "Lavande officinale"])])

page_formation("formation-module-2.html", "Formation Olfactothérapie animale — Module II | Au parfum des chevaux",
  "Module II de la formation en olfactothérapie animale : approche somato-émotionnelle, organes, vertèbres et émotions. Module autonome.",
  bandeau("096e88_895c6cef3d594a718177b625459bf3cd.jpg", "Formation · Module II", "Olfactothérapie animale",
          "Chevaux, chats & chiens — le lien entre tensions corporelles et émotions. Chaque module fonctionne indépendamment.",
          ["Huiles essentielles", "Somato-émotionnel", "Équilibre"], ("S'inscrire", lien_inscription("Module II"))),
  f"""<div class="colonnes">
  <div class="contenu apparait">
    <span class="script">Résumé</span><h2>Une approche systémique</h2>
    {paras(
      "Ce deuxième module est autonome et enrichit le premier avec une nouvelle approche : le lien entre les tensions corporelles de votre animal et les émotions associées.",
      "De nouvelles huiles essentielles vous sont présentées pour prévenir les maux, accompagner les traumas physiques et émotionnels, et décoder les perceptions somatiques de votre animal.")}
    {ul(["Théorie aroma & olfactothérapie", "Immersions olfactives", "Vision somato-émotionnelle",
         "Correspondance entre organes, vertèbres et émotions", "Introduction à l'anatomie ostéopathique animale"])}
    <div class="infos" style="grid-template-columns:1fr">
      <div class="info"><strong>Public</strong><p>Propriétaires, professionnels du bien-être animal, thérapeutes, ostéopathes, éducateurs, cavaliers, soignants. Participation possible sans avoir suivi le Module I.</p></div>
    </div>
  </div>
  <div class="encadre contenu apparait">
    <h3>Vous repartez avec</h3>
    {ul(["Une meilleure compréhension des besoins émotionnels et physiques de votre animal",
         "Des outils simples et applicables au quotidien",
         "La capacité d'identifier les correspondances somatiques et émotionnelles",
         "Un savoir-faire olfactif complet, en douceur et en sécurité",
         "Un book pédagogique envoyé en PDF",
         "Un flacon de votre huile essentielle choisie"])}
    <p><strong>Intervenante :</strong> Karine Peter, olfactothérapeute animale.<br><strong>Matériel fourni :</strong> huiles essentielles pour les exercices.</p>
  </div>
</div>""",
  "Le programme de la journée",
  [("I. L'olfactothérapie animale", ["Rappel des fondamentaux", "Introduction à l'intelligence végétale"]),
   ("II. Aromathérapie animalière", ["Sécurité et dosage pour chats, chiens et chevaux"]),
   ("III. Approche somato-émotionnelle", ["Lien organes – vertèbres – émotions", "Lecture émotionnelle du rachis"]),
   ("IV. Mise en pratique", ["Immersions olfactives guidées", "Huiles de fond à visée préventive", "Huiles d'accompagnement émotionnel et post-trauma"])])

page_formation("stage-communication-animale.html", "Stage — Initiation à la communication animale | Au parfum des chevaux",
  "Stage d'initiation à la communication animale avec les huiles essentielles comme support de perception et de dialogue.",
  bandeau("dd9a324d582b4a94a14550dbf396db0f.jpg", "Stage", "Initiation à la communication animale",
          "Une approche unique avec les huiles essentielles comme support de communication.",
          ["Olfactothérapie", "Connaissance de soi", "Communication animale"], ("Réserver", lien_inscription("Stage communication animale"))),
  f"""<div class="intro apparait">
  <figure>{img("096e88_a9bfc96db5314a508b8dcb9d3deed72f.jpg", "Affiche du stage de communication animale")}</figure>
  <div class="contenu">
    <span class="script">Le stage</span><h2>Ouvrir une voie de compréhension subtile</h2>
    {paras(
      "Cette initiation vous invite à ouvrir une voie de compréhension subtile et respectueuse envers les animaux qui vous entourent, et tout particulièrement ceux qui partagent votre quotidien.",
      "À travers une approche associant communication animale et huiles essentielles, vous explorerez la voie olfactive comme support de perception, de lien et de dialogue du sensible.",
      "Vous apprendrez à mieux comprendre vos propres capacités, à expérimenter la communication intuitive, et repartirez avec un flacon d'huile essentielle choisi en conscience.",
      "📄 Un support pédagogique complet vous est transmis en PDF à l'issue du stage.")}
  </div>
</div>""",
  "Au programme",
  [("Ouverture", ["Olfaction d'une huile essentielle d'ancrage"]),
   ("Apports théoriques", ["Qu'est-ce que la communication animale ?", "Les différentes manières de communiquer avec les animaux", "Les particularités de la communication chez le cheval"]),
   ("Les canaux de perception", ["La clairsentience", "Le clair-ressenti", "La clairaudience", "La clairvoyance"]),
   ("Cadre et posture", ["Éthique de la communication animale", "Neutralité, respect et non-interprétation"]),
   ("Olfactothérapie appliquée", ["Le rôle de l'olfaction dans la relation homme–animal", "Exploration de trois huiles essentielles comme supports de communication"])])

page_formation("stage-animaux-totems.html", "Stage — Connaissance de soi avec les animaux totems | Au parfum des chevaux",
  "Deux journées d'harmonisation des 7 centres énergétiques avec les animaux totems, co-animées par Karine Peter et Arnaud Lecomte.",
  bandeau("11062b_e42bbe0e91f2458e871d374a254d2e61.jpg", "Stage · 2 journées", "Connaissance de soi avec les animaux totems",
          "Co-animé avec Arnaud Lecomte, docteur en pharmacie et aromathérapeute.",
          ["Olfaction", "Purification", "Animaux totems"], ("Réserver", lien_inscription("Stage animaux totems"))),
  f"""<div class="colonnes">
  <div class="contenu apparait">
    <span class="script">Le stage</span><h2>À la rencontre de vous-même</h2>
    {paras(
      "Ce stage constitue une harmonisation de votre être sur les 7 centres énergétiques principaux du corps.",
      "Deux journées de soins individuels et collectifs, en conscience et en connexion avec la richesse des enseignements du règne animal.",
      "À l'issue du stage, vous pourrez constituer votre propre totem de guidance personnelle.")}
  </div>
  <div class="encadre contenu apparait">
    <h3>Pour chaque centre énergétique</h3>
    {paras("En connexion avec un animal totem maître, vous recevez des soins d'harmonisation variés :")}
    {ul(["Olfactions d'huiles essentielles choisies", "Techniques de soin en réflexo-aromathérapie", "Sonothérapie", "Méditations guidées à la rencontre de vos animaux totems"])}
  </div>
</div>""",
  "Deux journées",
  [("Journée 1", ["Olfaction d'une huile essentielle accompagnée du bol de cristal (Ré)", "Purification — ancrage et enracinement",
                  "Chakra racine <em>Muladhara</em> : en résonance avec l'écorce divine", "Chakra sacré <em>Svadhisthana</em> : présence dans son territoire sacré",
                  "Plexus solaire <em>Manipura</em> : son habit de lumière"]),
   ("Journée 2", ["Chakra du cœur <em>Anahata</em> : son cortège de souffles", "Chakra de la gorge <em>Vishuddha</em> : son défilé de couleurs",
                  "Troisième œil <em>Ajna</em> : son aperception céleste", "Chakra coronal <em>Sahasrara</em> : au-delà des cimes"])])

# ---------- Blog ----------
ARTICLE_HREF = "olfactotherapie-et-mediation-animale.html"
blog = f"""
<section>
  <div class="conteneur">
    <div class="centre apparait" style="max-width:640px;margin:0 auto 46px">
      <span class="script">Le blog</span><h1 style="font-size:clamp(2.4rem,5vw,3.6rem)">L'olfactothérapie animale</h1>
      <p style="color:var(--texte-doux)">Réflexions, découvertes et partages autour des odeurs, des émotions et du lien entre les espèces.</p>
    </div>
    <a class="formation apparait" href="{ARTICLE_HREF}">{img("096e88_3262551567944989959f5afa0447ca17.jpg", "Apprendre à sentir, c'est apprendre à aimer")}
      <div class="corps"><span class="surtitre">4 mai · 2 min de lecture</span><h3 style="font-size:2rem">L'olfactothérapie au service de la médiation animale</h3>
      <p>Quand l'odeur devient médiatrice du lien. L'olfactothérapie animale s'appuie sur un savoir-faire ancestral : utiliser les odeurs pour entrer en relation avec la mémoire émotionnelle, restaurer un équilibre intérieur et soutenir un processus d'accompagnement.</p>
      <span class="lien">Lire l'article →</span></div></a>
  </div>
</section>"""
page("blog.html", "Blog | Au parfum des chevaux", "Articles sur l'olfactothérapie animale, la médiation animale et les huiles essentielles.",
     blog, "096e88_3262551567944989959f5afa0447ca17.jpg")

article = f"""
<section>
  <article class="article">
    <p class="meta"><a href="blog.html">← Blog</a> · Karine Peter · 4 mai · 2 min de lecture</p>
    <h1 style="font-size:clamp(2.3rem,5vw,3.4rem)">L'olfactothérapie au service de la médiation animale</h1>
    <p class="script" style="font-size:1.6rem">Quand l'odeur devient médiatrice du lien</p>
    <figure style="margin:30px 0">{img("096e88_3262551567944989959f5afa0447ca17.jpg", "Apprendre à sentir, c'est apprendre à aimer", lazy=False)}</figure>
    <h2>Qu'est-ce que l'olfactothérapie animale ?</h2>
    {paras(
      "L'olfactothérapie animale s'appuie sur un savoir-faire ancestral : utiliser les odeurs pour entrer en relation avec la mémoire émotionnelle, restaurer un équilibre intérieur et soutenir un processus d'accompagnement.",
      "L'odorat possède une particularité unique parmi nos cinq sens : il est directement relié au système limbique, notre cerveau émotionnel, sans passer par le filtre du néocortex analytique.")}
    <blockquote>L'odeur précède le langage. Elle touche le ressenti avant la pensée.</blockquote>
    {paras(
      "Chaque être humain dispose d'une véritable bibliothèque olfactive. Une simple senteur peut réveiller un souvenir ancien, convoquer une émotion enfouie, réactiver une sensation corporelle oubliée. Ce sont principalement la mémoire épisodique et la mémoire émotionnelle qui sont mobilisées : hippocampe et amygdale travaillent en lien étroit via le bulbe olfactif.",
      "Chez l'animal aussi, la mémoire olfactive est déterminante. Les recherches démontrent que de nombreuses espèces possèdent une mémoire épisodique fonctionnelle. Leur monde est structuré par l'odeur : elle informe, rassure, alerte, sécurise.",
      "Ainsi, l'olfaction devient un langage primaire, commun à l'humain et à l'animal.")}
    <h2>Toutes les odeurs mènent au nez</h2>
    {paras(
      "Que ce soit chez nous, animal humain, ou chez les autres espèces, sentir est l'un des moyens les plus sûrs pour se sentir rasséréné, sécurisé ou alerté.",
      "L'éléphant d'Afrique remporte la palme en couvrant la plus grande diversité de gènes récepteurs olfactifs, environ 1 948, contre une centaine chez l'humain. Les chats en comptent entre 400 et 600, le chien entre 810 et 840.",
      "Les chevaux restent aussi en tête, avec 800 à 1 000 gènes. Ces chiffres restent des estimations, mais démontrent leur inclination à faire le lien avec leur vécu émotionnel.")}
    <h2>Tisser le lien avec la médiation animale</h2>
    {paras(
      "Par le biais des odeurs, les huiles essentielles deviennent les intercesseurs entre l'animal et l'humain, permettant une mise en lien favorable à une relation nouvelle.",
      "Reliée à la médiation animale, l'olfactothérapie va donc soutenir et renforcer l'espace relationnel entre les animaux et les humains, la qualité de leur lien, et participer à la co-régulation.",
      "La communication triangulaire entre les trois règnes — végétal, animal, humain — permet une globalité dans l'accompagnement, qu'il soit individuel ou dans l'altérité.",
      "À travers un processus d'accompagnement constructif, les huiles essentielles assistent l'animal dans le respect de son rythme et de son consentement absolu. Une approche déjà développée dans les années 1990 par la pionnière Caroline Ingraham, notamment avec un éléphanteau au Kenya.")}
    <h2>Apprendre à sentir, c'est apprendre à aimer</h2>
    {paras(
      "L'empathie est une de nos ressources fondamentales dans ces moments d'accompagnement. Notre neutralité laisse place à l'ouverture, à la curiosité et à l'émerveillement devant ce qui se joue dans les remous émotionnels.",
      "Sentir avec l'autre dans son cheminement, c'est l'aimer dans sa pudeur de défendre parfois l'indéfendable : être là, nu dans la porosité de l'instant, stable devant la fébrilité de l'autre.")}
    <h2>Conclusion</h2>
    {paras(
      "La combinaison de ces deux disciplines peut inviter des collaborations nouvelles et une médecine intégrative qui prend en compte l'être dans sa globalité.",
      "Sans sortir des structures déjà en place mais ensemble, trouver les atouts de nos compétences diverses pour les mettre au service d'un collectif renouvelé.")}
    <p class="script" style="font-size:1.7rem;margin-top:30px">Karine Peter</p>
  </article>
</section>"""
page(ARTICLE_HREF, "L'olfactothérapie au service de la médiation animale | Au parfum des chevaux",
     "Quand l'odeur devient médiatrice du lien : olfactothérapie animale, mémoire olfactive et médiation animale.",
     article, "096e88_3262551567944989959f5afa0447ca17.jpg")

# ---------- Podcasts ----------
# Lecteur Ausha : les nouveaux épisodes apparaissent tout seuls (flux https://feed.ausha.co/Wd8JdtkR1Vka).
AUSHA_SHOW = "Wd8JdtkR1Vka"
AUSHA_PAGE = "https://podcast.ausha.co/au-parfum-des-chevaux"
podcasts = f"""
<section>
  <div class="conteneur">
    <div class="centre apparait" style="max-width:680px;margin:0 auto 46px">
      <span class="script">Le podcast</span><h1 style="font-size:clamp(2.4rem,5vw,3.6rem)">Au parfum des chevaux</h1>
      <p style="color:var(--texte-doux)">Chaque mois, un nouvel épisode pour explorer le monde émotionnel des animaux, et des chevaux en particulier : olfactothérapie, neurosciences, éthologie et lien entre les espèces.</p>
    </div>
    <div class="apparait" style="max-width:900px;margin:0 auto;background:var(--papier);border-radius:var(--rayon);box-shadow:var(--ombre);overflow:hidden">
      <iframe name="Ausha Podcast Player" title="Lecteur du podcast Au parfum des chevaux" frameborder="0" loading="lazy" id="ausha-podcast" height="420" style="border:none;width:100%;height:420px;display:block" allow="autoplay; clipboard-write" src="https://player.ausha.co/?showId={AUSHA_SHOW}&amp;color=%2356696a&amp;display=horizontal&amp;playlist=true&amp;v=3&amp;playerId=ausha-podcast"></iframe>
    </div>
    <script src="https://player.ausha.co/ausha-player.js"></script>
    <div class="boutons apparait" style="justify-content:center;margin-top:34px">
      <a class="bouton" href="{AUSHA_PAGE}" target="_blank" rel="noopener">Tous les épisodes</a>
      <a class="bouton clair" href="https://feed.ausha.co/{AUSHA_SHOW}" target="_blank" rel="noopener">Flux RSS</a>
    </div>
    <p class="centre" style="color:var(--texte-doux);font-size:.95rem;margin-top:18px">Aussi disponible sur votre application de podcasts préférée.</p>
  </div>
</section>"""
page("podcasts.html", "Podcasts | Au parfum des chevaux",
     "Le podcast de Karine Peter : le monde émotionnel des animaux et des chevaux, olfactothérapie, neurosciences et éthologie. Un nouvel épisode chaque mois.",
     podcasts)

# ---------- Contact ----------
contact = f"""
<div class="heros">
  <div class="conteneur">
    <div>
      <span class="surtitre">Contact & rendez-vous</span>
      <h1><span class="script">Au plaisir</span>de vous rencontrer</h1>
      <p class="accroche">Les séances se font uniquement sur rendez-vous. Appelez-moi ou écrivez-moi : je vous réponds rapidement.</p>
      <div class="contact-grille">
        <a class="contact-carte" href="tel:{TEL_LIEN}"><span>Téléphone</span><strong>{TEL}</strong></a>
        <a class="contact-carte" href="{mailto('Demande de rendez-vous')}"><span>E-mail</span><strong style="font-size:1.15rem">{EMAIL}</strong></a>
      </div>
      <div class="contact-carte mt"><span>Lieu</span><strong>{LIEU}</strong><p style="margin:.4em 0 0;color:var(--texte-doux)">Déplacements possibles sur le lieu de vie de votre animal. Séances à distance sur photo.</p></div>
    </div>
    <div class="heros-photo">
      {img("096e88_933ada4efd404697a22d35c9c3042bc5.jpg", "Cheval dans les feuillages", lazy=False)}
    </div>
  </div>
</div>"""
page("contact.html", "Contact & rendez-vous | Au parfum des chevaux",
     "Prendre rendez-vous avec Karine Peter, olfactothérapeute animalier : téléphone, e-mail. En Métropole et à La Réunion.", contact,
     "096e88_933ada4efd404697a22d35c9c3042bc5.jpg")

# ---------- Mentions légales ----------
mentions = f"""
<section>
  <div class="conteneur etroit contenu">
    <h1 style="font-size:clamp(2.3rem,5vw,3.2rem)">Mentions légales</h1>
    <h2>Éditrice du site</h2>
    {paras(f"Karine Peter — {NOM_SITE}<br>Adresse : 466 chemin Badamier, 97410 Saint-Pierre, La Réunion<br>Téléphone : {TEL}<br>E-mail : <a href='mailto:{EMAIL}'>{EMAIL}</a><br>SIRET : {SIRET}<br>Numéro de déclaration d'activité (NDE) : {NDE}")}
    <h2>Hébergement</h2>
    {paras("GitHub Pages — GitHub, Inc., 88 Colin P. Kelly Jr. Street, San Francisco, CA 94107, États-Unis.")}
    <h2>Données personnelles</h2>
    {paras("Ce site ne dépose aucun cookie de mesure d'audience ni de publicité. Les polices de caractères sont chargées depuis Google Fonts.",
           "Les adresses e-mail confiées pour la newsletter sont gérées avec Brevo (Sendinblue SAS, France) et utilisées uniquement pour l'envoi de la lettre d'information. Chaque envoi contient un lien de désinscription. Vous pouvez à tout moment demander l'accès, la rectification ou la suppression de vos données en écrivant à " + f"<a href='mailto:{EMAIL}'>{EMAIL}</a>.")}
    <h2>Avertissement</h2>
    {paras("Les accompagnements proposés ne remplacent en aucun cas un suivi vétérinaire, comportemental ou médical. Ils viennent en complément.")}
    <h2>Financement</h2>
    {paras("Ce site a été financé par l'Union européenne dans le cadre du programme FEDER-FSE+ Réunion dont l'Autorité de gestion est la Région Réunion.")}
  </div>
</section>"""
page("mentions-legales.html", "Mentions légales | Au parfum des chevaux", "Mentions légales du site Au parfum des chevaux.",
     mentions, newsletter=False)

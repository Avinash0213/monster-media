"""Mobile fixes for the scroll film (applied to the built Next.js chunk).

1. Phones (<600px wide) use a lighter 960x540 frame set (frames/s) with a
   bigger decoded-frame cache, so scrubbing keeps up with fast flicks.
2. The canvas no longer uses the low-latency `desynchronized` mode and no
   longer wipes itself before each frame: both showed up as flicker on phones.
3. In letterbox (contain) mode the canvas is sized to the frame itself
   instead of the whole screen, so less is redrawn and composited per frame.
4. Scroll progress uses the stable 100svh stage height instead of
   window.innerHeight, which jumps when the mobile address bar hides.
5. On phones the empty bands above/below the film are filled with a soft,
   blurred "ambient" copy of the current frame.
Each edit must match exactly once, so re-running on patched code fails loudly.
"""
import sys, pathlib
root = pathlib.Path(__file__).resolve().parent.parent / "site/nx/static/chunks"
js = root / "02e9ftbycl7aw.js"
css = root / "35i69ul5sbzq6.css"

edits = [
    # set choice: phones -> s, tablets -> m, desktop -> d
    ('t((a=navigator,window.innerWidth<900||a.connection?.saveData?"m":"d"))',
     't((a=navigator,window.innerWidth<600||a.connection?.saveData?"s":window.innerWidth<900?"m":"d"))'),
    # define the s set (same timing/edges as m, smaller frames) + no desynchronized
    ('k=a.sets[s],t=j.getContext("2d",{alpha:!0,desynchronized:!0})',
     'k=(a.sets.s||(a.sets.s={...a.sets.m,path:"/frames/s/",width:960,height:540}),a.sets[s]),t=j.getContext("2d",{alpha:!0})'),
    # extra state: ambient canvas/context, last ambient time + source, canvas y offset
    ('I=!1,J=window.matchMedia',
     'I=!1,$a=null,$x=null,$o=!1,$t=0,$q=-1,$y=0,J=window.matchMedia'),
    # after layout: shrink canvas to the frame in contain mode; toggle ambient on phones
    ('c.dataset.fit=A,t.imageSmoothingQuality="high",',
     'c.dataset.fit=A,$y="contain"===A?z.y:0,j.style.top=$y?`${$y}px`:"",j.style.height=$y?`${z.h}px`:"",'
     'j.height=Math.round(($y?z.h:y)*u),'
     '(w<768&&"contain"===A&&!J?($a||($a=document.createElement("canvas"),$a.width=64,$a.height=36,'
     '$a.className="film-ambient",$a.setAttribute("aria-hidden","true"),$x=$a.getContext("2d"),'
     '$x.imageSmoothingQuality="medium",c.prepend($a)),c.dataset.amb="",$o=!0,$q=-1):($o=!1,delete c.dataset.amb)),'
     't.imageSmoothingQuality="high",'),
    # loader tuning per set
    ('{workers:6,cache:"d"===s?36:44,ahead:8,behind:4,maxDecodes:"d"===s?3:2}',
     '{workers:6,cache:"d"===s?36:"s"===s?72:44,ahead:"s"===s?10:8,behind:"s"===s?6:4,maxDecodes:"m"===s?2:3}'),
    # stable progress denominator
    ('g=Math.max(1,f.height-window.innerHeight)',
     'g=Math.max(1,f.height-(y||window.innerHeight))'),
    # draw without clearing, offset for the shrunken canvas
    ('("contain"===A&&t.clearRect(0,0,j.width,j.height),t.drawImage(c.bm,z.x*u,z.y*u,z.w*u,z.h*u)',
     '(t.drawImage(c.bm,z.x*u,(z.y-$y)*u,z.w*u,z.h*u)'),
    # refresh the ambient layer at most ~20x/s from the frame on screen
    ('r.current?.style.setProperty("--edge",c)})(w)};',
     'r.current?.style.setProperty("--edge",c)})(w),$o&&$q!==C.src&&F-$t>=50&&'
     '(()=>{let b=L.bitmaps.get(C.src);b&&($x.drawImage(b,0,0,64,36),$q=C.src,$t=F)})()};'),
    # cleanup
    ('()=>{cancelAnimationFrame(G),N.disconnect(),L?.destroy()}',
     '()=>{cancelAnimationFrame(G),N.disconnect(),L?.destroy(),$a?.remove(),delete c.dataset.amb,j.style.top="",j.style.height=""}'),
]

src = js.read_text()
for old, new in edits:
    n = src.count(old)
    if n != 1:
        sys.exit(f"expected 1 match, found {n}: {old[:70]}")
    src = src.replace(old, new)
js.write_text(src)

css_add = """
/* mobile ambient fill (scripts/patch-mobile-film.py) */
.film-ambient{position:absolute;left:-12%;top:-8%;width:124%;height:116%;pointer-events:none;filter:blur(36px) saturate(1.35);opacity:1;transform:translateZ(0)}
.film-sticky[data-amb]>canvas:not(.film-ambient){-webkit-mask-image:linear-gradient(to bottom,#0000,#000 9%,#000 91%,#0000);mask-image:linear-gradient(to bottom,#0000,#000 9%,#000 91%,#0000)}
.film-sticky[data-amb] .edge-top{background:linear-gradient(to bottom,var(--color-ink) 0%,#0d0d0fb3 35%,#0d0d0f00 100%)}
.film-sticky[data-amb] .edge-bottom{background:linear-gradient(to top,var(--color-ink) 0%,#0d0d0fb3 35%,#0d0d0f00 100%)}
"""
c = css.read_text()
if "film-ambient" in c:
    sys.exit("css already patched")
css.write_text(c.rstrip("\n") + "\n" + css_add)
print("patched")

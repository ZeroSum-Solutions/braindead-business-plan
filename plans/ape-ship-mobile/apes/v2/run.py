import json, subprocess, sys, urllib.request, concurrent.futures as cf
from pathlib import Path
REF = str(Path(__file__).resolve().parent.parent / "ham.png")  # plans/ape-ship-mobile/apes/ham.png
BASE = ("Match ONLY the render style, materials and lighting of the reference image: soft 3D animated companion character, "
        "premium plush vinyl toy look, matte clay-like fur, soft studio key light. Do NOT copy the reference helmet, species or face: "
        "this is a different character with a clearly different helmet. Head and shoulders centred, three-quarter view, lovable and friendly, "
        "white space suit collar. Pure solid black background, no gradient, no stars, no text, no logo, no orange light. "
        "Bold simple silhouette that reads at 24px avatar size. Character: ")
C = {
 "ink":  "INK, the brand designer: a young ORANGUTAN with long shaggy auburn-orange hair and wide cheek pads. Helmet: a tall vertical oval glass dome with a thick white ribbed collar ring, hair filling the top of the dome. A tiny white pencil tucked in the collar. Dreamy creative half-smile.",
 "forge":"FORGE, the builder: a big silverback GORILLA with a broad dark face and heavy brow. Helmet: a chunky industrial hard-shell helmet in matte gunmetal grey with a flat rectangular visor window, side bolts and a short antenna. Calm, strong, dependable look.",
 "reel": "REEL, the video producer: a MANDRILL monkey with its iconic bright red nose stripe and blue ridged cheeks, golden beard. Helmet: a sleek white racing-style helmet with the dark tinted visor flipped up and a built-in headset microphone arm. Energetic grin.",
 "loop": "LOOP, the email and lifecycle lead: a white-handed GIBBON with pale cream fur ringing a dark small face and big round eyes. Helmet: a minimal open-face helmet made of a single thin white halo ring around the head with a clear curved face shield, very light and airy. Gentle, curious expression.",
 "deal": "DEAL, the partnerships lead: an older OLIVE BABOON with a long muzzle and a distinguished grey-silver mane. Helmet: a vintage brass-and-white deep-sea-diver style space helmet with a round porthole window and rivets. A small white bow tie under the collar. Warm knowing smile, one raised eyebrow.",
 "stock":"STOCK, the inventory lead: a JAPANESE MACAQUE (snow monkey) with a pink-red face and fluffy grey-brown fur. Helmet: a cosy quilted white padded helmet like a puffer jacket, with a wide rounded-square clear visor. Content, cosy expression.",
 "tick": "TICK, the scheduler: a CAPUCHIN monkey with a cream-white face and a dark brown cap of fur on top of the head. Helmet: a compact matte black helmet with a flat wraparound clear visor and a tiny round dial on the side. Small round wire glasses inside the helmet. Alert, precise, friendly look.",
}
def run(name):
    p = BASE + C[name]
    out = subprocess.run(["higgsfield","generate","create","nano_banana_pro","--prompt",p,"--image",REF,
        "--aspect_ratio","1:1","--resolution","2k","--wait","--wait-timeout","15m","--json"],
        capture_output=True, text=True, stdin=subprocess.DEVNULL)
    if out.returncode: return name, "ERR "+out.stderr[-400:]
    d = json.loads(out.stdout); job = d[0] if isinstance(d,list) else d
    open(f"gen-{name}.json","w").write(json.dumps(d,indent=1))
    urllib.request.urlretrieve(job["result_url"], f"{name}.png")
    return name, "OK"
names = sys.argv[1:] or list(C)
with cf.ThreadPoolExecutor(7) as ex:
    for n, s in ex.map(run, names): print(n, s, flush=True)
